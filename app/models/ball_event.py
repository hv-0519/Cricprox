"""
Ball Event Model
================
"""

from app.models import db
from datetime import datetime
import uuid

class BallEvent(db.Model):
    __tablename__ = 'ball_events'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    match_id = db.Column(db.String(36), db.ForeignKey('matches.id'), nullable=False, index=True)
    
    # Ball Identification
    innings = db.Column(db.Integer, nullable=False)
    over_number = db.Column(db.Integer, nullable=False)
    ball_number = db.Column(db.Integer, nullable=False)
    
    # Players
    bowler_id = db.Column(db.String(36), db.ForeignKey('players.id'), nullable=False)
    batsman_striker_id = db.Column(db.String(36), db.ForeignKey('players.id'), nullable=False)
    batsman_non_striker_id = db.Column(db.String(36), db.ForeignKey('players.id'))
    
    # Event Details
    event_type = db.Column(db.String(20), nullable=False)
    runs_scored = db.Column(db.Integer, default=0)
    extras = db.Column(db.Integer, default=0)
    
    is_wicket = db.Column(db.Boolean, default=False)
    wicket_type = db.Column(db.String(30))
    dismissed_player_id = db.Column(db.String(36), db.ForeignKey('players.id'))
    fielder_id = db.Column(db.String(36), db.ForeignKey('players.id'))
    
    # Shot Metadata
    is_boundary = db.Column(db.Boolean, default=False)
    is_six = db.Column(db.Boolean, default=False)
    shot_type = db.Column(db.String(50))
    bowling_line = db.Column(db.String(20))
    bowling_length = db.Column(db.String(20))
    
    # Wagon Wheel Coordinates
    impact_x = db.Column(db.Float)
    impact_y = db.Column(db.Float)
    
    # Commentary
    commentary = db.Column(db.Text)
    
    timestamp = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    
    # Relationships
    bowler = db.relationship('Player', foreign_keys=[bowler_id])
    batsman_striker = db.relationship('Player', foreign_keys=[batsman_striker_id])
    
    def to_dict(self):
        return {
            'id': self.id,
            'match_id': self.match_id,
            'innings': self.innings,
            'over': f"{self.over_number}.{self.ball_number}",
            'bowler': self.bowler.full_name if self.bowler else None,
            'batsman': self.batsman_striker.full_name if self.batsman_striker else None,
            'runs': self.runs_scored,
            'extras': self.extras,
            'is_wicket': self.is_wicket,
            'wicket_type': self.wicket_type,
            'is_boundary': self.is_boundary,
            'is_six': self.is_six,
            'commentary': self.commentary
        }
    
    def __repr__(self):
        return f'<BallEvent {self.match_id} {self.innings}.{self.over_number}.{self.ball_number}>'

# Create indexes
from sqlalchemy import Index
Index('idx_ball_match_innings_over', BallEvent.match_id, BallEvent.innings, 
      BallEvent.over_number, BallEvent.ball_number)
