"""
Analytics Routes
================
"""

from flask import Blueprint, request, jsonify, current_app
from app.models import Match, BallEvent

analytics_bp = Blueprint('analytics', __name__, url_prefix='/api/analytics')

@analytics_bp.route('/matches/<match_id>/wagon-wheel/<player_id>', methods=['GET'])
def get_wagon_wheel(match_id, player_id):
    '''Get wagon wheel for batsman'''
    ball_events = BallEvent.query.filter_by(
        match_id=match_id,
        batsman_striker_id=player_id
    ).all()
    
    wagon = current_app.analytics_engine.generate_wagon_wheel(
        [be.to_dict() for be in ball_events],
        player_id
    )
    
    return jsonify(wagon)

@analytics_bp.route('/matches/<match_id>/manhattan', methods=['GET'])
def get_manhattan(match_id):
    '''Get Manhattan chart'''
    innings = request.args.get('innings', 1, type=int)
    
    ball_events = BallEvent.query.filter_by(
        match_id=match_id,
        innings=innings
    ).all()
    
    manhattan = current_app.analytics_engine.generate_manhattan_chart(
        [be.to_dict() for be in ball_events],
        innings
    )
    
    return jsonify(manhattan)

@analytics_bp.route('/matches/<match_id>/worm', methods=['GET'])
def get_worm(match_id):
    '''Get worm graph'''
    ball_events = BallEvent.query.filter_by(match_id=match_id).all()
    
    worm = current_app.analytics_engine.generate_worm_graph(
        [be.to_dict() for be in ball_events]
    )
    
    return jsonify(worm)

@analytics_bp.route('/matches/<match_id>/win-probability', methods=['GET'])
def get_win_probability(match_id):
    '''Get current win probability'''
    match = Match.query.get_or_404(match_id)
    
    match_state = {
        'score': match.current_score,
        'wickets': match.current_wickets,
        'overs': match.current_over,
        'total_overs': match.overs,
        'target': 0  # Calculate from innings 1 if innings 2
    }
    
    prediction = current_app.win_predictor.predict_live(match_state)
    
    return jsonify(prediction)

print("✅ API route files created")