"""
Tournament Routes
=================
"""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app.models import db, Tournament, Match, Team
from app.services.tournament_manager import TournamentScheduler
from datetime import datetime

tournaments_bp = Blueprint('tournaments', __name__, url_prefix='/api/tournaments')

@tournaments_bp.route('/', methods=['GET'])
def get_tournaments():
    '''Get all tournaments'''
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    
    tournaments = Tournament.query.order_by(Tournament.start_date.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )
    
    return jsonify({
        'tournaments': [t.to_dict() for t in tournaments.items],
        'total': tournaments.total
    })

@tournaments_bp.route('/<tournament_id>', methods=['GET'])
def get_tournament(tournament_id):
    '''Get tournament details'''
    tournament = Tournament.query.get_or_404(tournament_id)
    return jsonify(tournament.to_dict())

@tournaments_bp.route('/', methods=['POST'])
@jwt_required()
def create_tournament():
    '''Create new tournament'''
    data = request.json
    
    tournament = Tournament(
        name=data['name'],
        format=data['format'],
        match_format=data['match_format'],
        start_date=datetime.fromisoformat(data['start_date']),
        end_date=datetime.fromisoformat(data['end_date']) if data.get('end_date') else None,
        organization_id=data.get('organization_id')
    )
    
    db.session.add(tournament)
    db.session.commit()
    
    return jsonify(tournament.to_dict()), 201

@tournaments_bp.route('/<tournament_id>/fixtures', methods=['POST'])
@jwt_required()
def generate_fixtures(tournament_id):
    '''Generate tournament fixtures'''
    tournament = Tournament.query.get_or_404(tournament_id)
    data = request.json
    
    # Get teams
    team_ids = data.get('team_ids', [])
    
    # Create scheduler
    scheduler = TournamentScheduler(tournament_id, tournament.name)
    
    for team_id in team_ids:
        team = Team.query.get(team_id)
        if team:
            scheduler.add_team(team_id, team.name)
    
    # Generate fixtures
    fixtures = scheduler.generate_round_robin_fixtures(
        start_date=tournament.start_date,
        matches_per_day=data.get('matches_per_day', 2),
        rest_days_between_matches=data.get('rest_days', 1)
    )
    
    # Create match records
    for fixture in fixtures:
        match = Match(
            team_a_id=fixture['team_a_id'],
            team_b_id=fixture['team_b_id'],
            match_format=tournament.match_format,
            overs=20 if tournament.match_format == 'T20' else 50,
            venue=fixture['venue'],
            match_date=fixture['date'],
            tournament_id=tournament_id
        )
        db.session.add(match)
    
    db.session.commit()
    
    return jsonify({
        'fixtures': fixtures,
        'total_matches': len(fixtures)
    })

@tournaments_bp.route('/<tournament_id>/standings', methods=['GET'])
def get_standings(tournament_id):
    '''Get tournament standings'''
    tournament = Tournament.query.get_or_404(tournament_id)
    
    # Get matches
    matches = Match.query.filter_by(
        tournament_id=tournament_id,
        status='COMPLETED'
    ).all()
    
    # Create scheduler and update standings
    scheduler = TournamentScheduler(tournament_id, tournament.name)
    
    # Process matches to update standings
    # (In real app, this would be cached in tournament.standings)
    
    standings = scheduler.get_standings()
    
    return jsonify({
        'standings': [
            {
                'position': idx + 1,
                'team_name': team.team_name,
                'played': team.matches_played,
                'won': team.wins,
                'lost': team.losses,
                'points': team.points,
                'nrr': team.net_run_rate
            }
            for idx, team in enumerate(standings)
        ]
    })