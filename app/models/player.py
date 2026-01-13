"""
Player Model
============
"""

from app.models import db
from datetime import datetime
import uuid
from sqlalchemy.dialects.postgresql import JSON, ARRAY

class Player(db.Model):
    __tablename__ = 'players'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = db.Column(db.String(36), db.ForeignKey('users.id'))
    team_id = db.Column(db.String(36), db.ForeignKey('teams.id'))
    
    full_name = db.Column(db.String(255), nullable=False)
    jersey_number = db.Column(db.Integer)
    
    batting_style = db.Column(db.String(50))
    bowling_style = db.Column(db.String(50))
    
    # Career Stats (JSONB)
    career_stats = db.Column(JSON, default={
        'batting': {
            'innings': 0, 'runs': 0, 'balls_faced': 0,
            'hundreds': 0, 'fifties': 0, 'highest_score': 0,
            'strike_rate': 0.0, 'average': 0.0
        },
        'bowling': {
            'innings': 0, 'wickets': 0, 'runs_conceded': 0,
            'balls_bowled': 0, 'economy': 0.0, 'average': 0.0,
            'best_figures': '0/0'
        }
    })
    
    # AI Scouting
    skill_rating = db.Column(db.Float, default=0.0)
    specialization_tags = db.Column(ARRAY(db.String), default=[])
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'full_name': self.full_name,
            'jersey_number': self.jersey_number,
            'batting_style': self.batting_style,
            'bowling_style': self.bowling_style,
            'career_stats': self.career_stats,
            'skill_rating': self.skill_rating,
            'specialization_tags': self.specialization_tags
        }
    
    def __repr__(self):
        return f'<Player {self.full_name}>'