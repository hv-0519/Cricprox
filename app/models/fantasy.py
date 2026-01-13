"""
Fantasy Points Model
====================
"""

from app.models import db
from datetime import datetime
import uuid
from sqlalchemy.dialects.postgresql import JSON

class FantasyPoints(db.Model):
    __tablename__ = 'fantasy_points'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    match_id = db.Column(db.String(36), db.ForeignKey('matches.id'), nullable=False, index=True)
    player_id = db.Column(db.String(36), db.ForeignKey('players.id'), nullable=False, index=True)
    
    # Points Breakdown
    batting_points = db.Column(db.Float, default=0.0)
    bowling_points = db.Column(db.Float, default=0.0)
    fielding_points = db.Column(db.Float, default=0.0)
    bonus_points = db.Column(db.Float, default=0.0)
    total_points = db.Column(db.Float, default=0.0)
    
    # Multipliers Applied
    multipliers_applied = db.Column(JSON, default={})
    
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    player = db.relationship('Player', backref='fantasy_scores')
    
    __table_args__ = (
        db.UniqueConstraint('match_id', 'player_id', name='uq_match_player'),
    )
    
    def to_dict(self):
        return {
            'id': self.id,
            'match_id': self.match_id,
            'player_id': self.player_id,
            'player_name': self.player.full_name if self.player else None,
            'points': {
                'batting': self.batting_points,
                'bowling': self.bowling_points,
                'fielding': self.fielding_points,
                'bonus': self.bonus_points,
                'total': self.total_points
            },
            'multipliers': self.multipliers_applied
        }
    
    def __repr__(self):
        return f'<FantasyPoints {self.player_id} - {self.total_points}>'

print("✅ Match, BallEvent, and Fantasy models created")