"""
Match Model
===========
"""

from app.models import db
from datetime import datetime
import uuid
from sqlalchemy.dialects.postgresql import JSON

class Match(db.Model):
    __tablename__ = 'matches'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    
    # Teams
    team_a_id = db.Column(db.String(36), db.ForeignKey('teams.id'), nullable=False)
    team_b_id = db.Column(db.String(36), db.ForeignKey('teams.id'), nullable=False)
    
    # Match Details
    match_format = db.Column(db.String(20), nullable=False)
    overs = db.Column(db.Integer, nullable=False)
    
    venue = db.Column(db.String(255))
    match_date = db.Column(db.DateTime, nullable=False)
    
    tournament_id = db.Column(db.String(36), db.ForeignKey('tournaments.id'))
    
    # Toss
    toss_winner_id = db.Column(db.String(36), db.ForeignKey('teams.id'))
    elected_to = db.Column(db.String(10))
    batting_first_id = db.Column(db.String(36), db.ForeignKey('teams.id'))
    
    # Match State
    status = db.Column(db.String(20), default='SCHEDULED')
    current_innings = db.Column(db.Integer, default=1)
    current_over = db.Column(db.Float, default=0.0)
    current_score = db.Column(db.Integer, default=0)
    current_wickets = db.Column(db.Integer, default=0)
    
    # Result
    winner_id = db.Column(db.String(36), db.ForeignKey('teams.id'))
    result_margin = db.Column(db.String(100))
    
    # Officials
    scorer_id = db.Column(db.String(36), db.ForeignKey('users.id'))
    umpire_1_id = db.Column(db.String(36), db.ForeignKey('users.id'))
    umpire_2_id = db.Column(db.String(36), db.ForeignKey('users.id'))
    
    # Verification
    result_verified = db.Column(db.Boolean, default=False)
    verification_signatures = db.Column(JSON)
    
    # Analytics
    live_win_probability = db.Column(JSON)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    team_a = db.relationship('Team', foreign_keys=[team_a_id])
    team_b = db.relationship('Team', foreign_keys=[team_b_id])
    ball_events = db.relationship('BallEvent', backref='match', lazy='dynamic',
                                   cascade='all, delete-orphan')
    
    def to_dict(self):
        return {
            'id': self.id,
            'team_a': self.team_a.to_dict() if self.team_a else None,
            'team_b': self.team_b.to_dict() if self.team_b else None,
            'match_format': self.match_format,
            'overs': self.overs,
            'venue': self.venue,
            'match_date': self.match_date.isoformat() if self.match_date else None,
            'status': self.status,
            'current_state': {
                'innings': self.current_innings,
                'score': self.current_score,
                'wickets': self.current_wickets,
                'overs': self.current_over
            },
            'result': {
                'winner_id': self.winner_id,
                'margin': self.result_margin
            } if self.winner_id else None
        }
    
    def __repr__(self):
        return f'<Match {self.id}>'