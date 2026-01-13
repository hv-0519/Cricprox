"""
Tournament Model
================
"""

from app.models import db
from datetime import datetime
import uuid
from sqlalchemy.dialects.postgresql import JSON

class Tournament(db.Model):
    __tablename__ = 'tournaments'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name = db.Column(db.String(255), nullable=False)
    
    format = db.Column(db.String(50))  # ROUND_ROBIN, KNOCKOUT, LEAGUE_PLAYOFF
    match_format = db.Column(db.String(20), nullable=False)  # T20, ODI, TEST
    
    start_date = db.Column(db.DateTime, nullable=False)
    end_date = db.Column(db.DateTime)
    
    organization_id = db.Column(db.String(36), db.ForeignKey('organizations.id'))
    
    # Standings (JSONB)
    standings = db.Column(JSON, default={})
    sponsors = db.Column(JSON, default=[])
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    matches = db.relationship('Match', backref='tournament', lazy='dynamic')
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'format': self.format,
            'match_format': self.match_format,
            'start_date': self.start_date.isoformat() if self.start_date else None,
            'end_date': self.end_date.isoformat() if self.end_date else None,
            'standings': self.standings
        }
    
    def __repr__(self):
        return f'<Tournament {self.name}>'

print("✅ Config and Model files created")