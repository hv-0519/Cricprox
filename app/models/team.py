"""
Team Model
==========
"""

from app.models import db
from datetime import datetime
import uuid

class Team(db.Model):
    __tablename__ = 'teams'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name = db.Column(db.String(255), nullable=False)
    short_name = db.Column(db.String(10), nullable=False)
    logo_url = db.Column(db.String(500))
    
    organization_id = db.Column(db.String(36), db.ForeignKey('organizations.id'))
    home_ground = db.Column(db.String(255))
    
    # Statistics
    total_matches = db.Column(db.Integer, default=0)
    wins = db.Column(db.Integer, default=0)
    losses = db.Column(db.Integer, default=0)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    players = db.relationship('Player', backref='team', lazy='dynamic')
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'short_name': self.short_name,
            'logo_url': self.logo_url,
            'stats': {
                'matches': self.total_matches,
                'wins': self.wins,
                'losses': self.losses
            }
        }
    
    def __repr__(self):
        return f'<Team {self.name}>'