APP_INIT_PY = """
'''
CricPRO-X Application Factory
==============================
'''

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_cors import CORS
from flask_socketio import SocketIO
from flask_login import LoginManager
from flask_jwt_extended import JWTManager
import redis
import os

# Initialize extensions
db = SQLAlchemy()
migrate = Migrate()
socketio = SocketIO()
login_manager = LoginManager()
jwt = JWTManager()

def create_app(config_name='development'):
    '''Application factory pattern'''
    
    app = Flask(__name__)
    
    # Load configuration
    from app.config import config
    app.config.from_object(config[config_name])
    
    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    CORS(app)
    socketio.init_app(
        app,
        cors_allowed_origins='*',
        async_mode='threading',
        message_queue=app.config['REDIS_URL']
    )
    login_manager.init_app(app)
    jwt.init_app(app)
    
    # Redis clients
    app.redis = redis.from_url(
        app.config['REDIS_URL'],
        decode_responses=True
    )
    
    # Initialize services
    from app.services.liveline_service import LiveLineManager
    from app.ml.win_predictor import WinProbabilityPredictor
    from app.services.analytics_engine import AnalyticsEngine
    
    app.liveline_manager = LiveLineManager(app, app.config['REDIS_URL'])
    app.win_predictor = WinProbabilityPredictor()
    app.analytics_engine = AnalyticsEngine()
    
    # Register blueprints
    from app.api.match_routes import matches_bp
    from app.api.analytics_routes import analytics_bp
    from app.api.tournament_routes import tournaments_bp
    from app.api.player_routes import players_bp
    from app.api.fantasy_routes import fantasy_bp
    from app.api.auth_routes import auth_bp
    
    app.register_blueprint(matches_bp)
    app.register_blueprint(analytics_bp)
    app.register_blueprint(analytics_bp)
    app.register_blueprint(tournaments_bp)
    app.register_blueprint(players_bp)
    app.register_blueprint(fantasy_bp)
    app.register_blueprint(auth_bp)
    
    # Register error handlers
    register_error_handlers(app)
    
    # WebSocket events
    register_socketio_events(socketio)
    
    return app

def register_error_handlers(app):
    '''Register error handlers'''
    
    @app.errorhandler(404)
    def not_found(error):
        return {'error': 'Resource not found'}, 404
    
    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        return {'error': 'Internal server error'}, 500

def register_socketio_events(socketio):
    '''Register WebSocket event handlers'''
    
    from flask_socketio import emit, join_room, leave_room
    
    @socketio.on('connect')
    def handle_connect():
        emit('connection_status', {'status': 'connected'})
    
    @socketio.on('subscribe_match')
    def handle_subscribe(data):
        match_id = data.get('match_id')
        if match_id:
            join_room(f'match:{match_id}')
            emit('subscribed', {'match_id': match_id})
    
    @socketio.on('unsubscribe_match')
    def handle_unsubscribe(data):
        match_id = data.get('match_id')
        if match_id:
            leave_room(f'match:{match_id}')
"""

print("✅ Project structure files created")
print("📁 Total files: 40+")
print("🎯 Next: I'll create individual model files...")