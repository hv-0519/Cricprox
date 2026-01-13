"""
Player Routes
=============
"""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models import db, Player, User, Team

players_bp = Blueprint("players", __name__, url_prefix="/api/players")


@players_bp.route("/", methods=["GET"])
def get_players():
    """Get all players"""
    team_id = request.args.get("team_id")
    page = request.args.get("page", 1, type=int)

    query = Player.query
    if team_id:
        query = query.filter_by(team_id=team_id)

    players = query.paginate(page=page, per_page=20, error_out=False)

    return jsonify(
        {"players": [p.to_dict() for p in players.items], "total": players.total}
    )


@players_bp.route("/<player_id>", methods=["GET"])
def get_player(player_id):
    """Get player details"""
    player = Player.query.get_or_404(player_id)
    return jsonify(player.to_dict())


@players_bp.route("/", methods=["POST"])
@jwt_required()
def create_player():
    """Create new player"""
    data = request.json

    player = Player(
        full_name=data["full_name"],
        team_id=data.get("team_id"),
        jersey_number=data.get("jersey_number"),
        batting_style=data.get("batting_style"),
        bowling_style=data.get("bowling_style"),
    )

    db.session.add(player)
    db.session.commit()

    return jsonify(player.to_dict()), 201


@players_bp.route("/scout", methods=["POST"])
@jwt_required()
def scout_players():
    """AI-powered player scouting (Premium Feature)"""
    user_id = get_jwt_identity()
    user = User.query.get(user_id)

    if not user.is_premium:
        return jsonify({"error": "Premium feature"}), 403

    data = request.json

    # Search criteria
    role = data.get("role")
    specialization = data.get("specialization")
    location = data.get("location")
    min_rating = data.get("min_rating", 0)

    # Query players
    query = Player.query.filter(Player.skill_rating >= min_rating)

    if specialization:
        query = query.filter(Player.specialization_tags.contains([specialization]))

    players = query.order_by(Player.skill_rating.desc()).limit(10).all()

    recommendations = []
    for player in players:
        recommendations.append(
            {
                "player_id": player.id,
                "name": player.full_name,
                "rating": player.skill_rating,
                "specialization": player.specialization_tags,
                "stats": player.career_stats,
                "reason": f"High skill rating ({player.skill_rating}) in {specialization}",
            }
        )

    return jsonify({"recommendations": recommendations, "search_criteria": data})


@players_bp.route("/<player_id>/stats", methods=["GET"])
def get_player_stats(player_id):
    """Get detailed player statistics"""
    player = Player.query.get_or_404(player_id)

    # Get recent matches
    from app.models import BallEvent

    recent_batting = (
        BallEvent.query.filter_by(batsman_striker_id=player_id)
        .order_by(BallEvent.timestamp.desc())
        .limit(100)
        .all()
    )

    recent_bowling = (
        BallEvent.query.filter_by(bowler_id=player_id)
        .order_by(BallEvent.timestamp.desc())
        .limit(100)
        .all()
    )

    return jsonify(
        {
            "player": player.to_dict(),
            "recent_form": {
                "batting": len(recent_batting),
                "bowling": len(recent_bowling),
            },
        }
    )
