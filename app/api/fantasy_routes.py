"""
Fantasy Routes
==============
"""

from flask import Blueprint, request, jsonify
from app.models import Match, FantasyPoints, Player
from app.services.fantasy_calculator import FantasyPointsCalculator

fantasy_bp = Blueprint('fantasy', __name__, url_prefix='/api/fantasy')

@fantasy_bp.route('/matches/<match_id>/leaderboard', methods=['GET'])
def get_fantasy_leaderboard(match_id):
    '''Get fantasy points leaderboard'''
    match = Match.query.get_or_404(match_id)
    
    fantasy_scores = FantasyPoints.query.filter_by(match_id=match_id)\
        .order_by(FantasyPoints.total_points.desc())\
        .limit(20).all()
    
    return jsonify({
        'leaderboard': [fp.to_dict() for fp in fantasy_scores],
        'match': match.to_dict()
    })

@fantasy_bp.route('/matches/<match_id>/insights', methods=['GET'])
def get_fantasy_insights(match_id):
    '''Get fantasy team selection insights'''
    fantasy_scores = FantasyPoints.query.filter_by(match_id=match_id)\
        .order_by(FantasyPoints.total_points.desc()).all()
    
    if not fantasy_scores:
        return jsonify({'error': 'No fantasy data available'}), 404
    
    # Find top performers by role
    top_batsman = None
    top_bowler = None
    captain_pick = fantasy_scores[0] if fantasy_scores else None
    
    for fp in fantasy_scores:
        if fp.batting_points > 0 and not top_batsman:
            top_batsman = fp
        if fp.bowling_points > 0 and not top_bowler:
            top_bowler = fp
    
    return jsonify({
        'captain_pick': captain_pick.to_dict() if captain_pick else None,
        'top_batsman': top_batsman.to_dict() if top_batsman else None,
        'top_bowler': top_bowler.to_dict() if top_bowler else None,
        'differential_pick': fantasy_scores[-1].to_dict() if len(fantasy_scores) > 1 else None
    })

@fantasy_bp.route('/players/<player_id>/fantasy-history', methods=['GET'])
def get_player_fantasy_history(player_id):
    '''Get player's fantasy points history'''
    limit = request.args.get('limit', 10, type=int)
    
    fantasy_scores = FantasyPoints.query.filter_by(player_id=player_id)\
        .order_by(FantasyPoints.updated_at.desc())\
        .limit(limit).all()
    
    return jsonify({
        'player_id': player_id,
        'history': [fp.to_dict() for fp in fantasy_scores],
        'average_points': sum(fp.total_points for fp in fantasy_scores) / len(fantasy_scores) if fantasy_scores else 0
    })

print("✅ All API route files created")