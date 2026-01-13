# ============================================================================
# FILE: README.md
# ============================================================================

README = """
# CricPRO-X: Professional Cricket Ecosystem

A comprehensive cricket platform merging grassroots scoring (CricHeroes) with professional analytics (CREX).

## 🏏 Features

- **Ball-by-Ball Scoring**: Robust state machine handling all cricket events
- **Live Line**: <50ms WebSocket updates
- **AI Win Predictor**: XGBoost model with real-time probability
- **Visual Analytics**: Wagon Wheels, Manhattan Charts, Worm Graphs
- **Fantasy Points**: Context-aware scoring system
- **Tournament Management**: Automated scheduling with NRR calculation
- **AI Highlights**: Automated highlight detection from video/audio
- **Multi-Tenant**: Organizations, teams, players with role-based access

## 🚀 Quick Start

### Prerequisites

- Python 3.14+
- PostgreSQL 14+
- Redis 7+

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/cricprox.git
cd cricprox
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\\Scripts\\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Setup environment variables**
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. **Initialize database**
```bash
createdb cricprox_db
python manage.py db upgrade
python manage.py seed  # Optional: Load sample data
```

6. **Start Redis**
```bash
redis-server
```

7. **Run application**
```bash
python run.py
```

Visit http://localhost:5000

## 🐳 Docker Deployment

```bash
docker-compose up -d
```

## 📚 API Documentation

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/auth/me` - Get current user

### Matches
- `GET /api/matches` - List matches
- `GET /api/matches/<id>` - Get match details
- `POST /api/matches` - Create match
- `POST /api/matches/<id>/ball` - Record ball event
- `GET /api/matches/<id>/scorecard` - Get scorecard
- `GET /api/matches/<id>/commentary` - Get commentary

### Analytics
- `GET /api/analytics/matches/<id>/wagon-wheel/<player_id>` - Wagon wheel
- `GET /api/analytics/matches/<id>/manhattan` - Manhattan chart
- `GET /api/analytics/matches/<id>/worm` - Worm graph
- `GET /api/analytics/matches/<id>/win-probability` - Win probability

### Tournaments
- `GET /api/tournaments` - List tournaments
- `POST /api/tournaments` - Create tournament
- `POST /api/tournaments/<id>/fixtures` - Generate fixtures
- `GET /api/tournaments/<id>/standings` - Get standings

### Fantasy
- `GET /api/fantasy/matches/<id>/leaderboard` - Fantasy leaderboard
- `GET /api/fantasy/matches/<id>/insights` - Team selection insights

### Players (Premium)
- `POST /api/players/scout` - AI-powered player scouting

## 🔧 Architecture

### Tech Stack
- **Backend**: Flask, Python 3.14+
- **Database**: PostgreSQL 14+ with JSONB
- **Cache**: Redis 7+
- **WebSocket**: Flask-SocketIO
- **ML**: XGBoost, scikit-learn, OpenCV

### Directory Structure
```
cricprox/
├── app/
│   ├── models/          # SQLAlchemy models
│   ├── services/        # Business logic
│   ├── ml/              # ML models
│   ├── api/             # Flask blueprints
│   ├── utils/           # Helpers
│   └── templates/       # HTML templates
├── static/              # CSS, JS, images
├── tests/               # Unit tests
└── migrations/          # Database migrations
```

## 📊 Performance

- **LiveLine Latency**: <50ms average
- **Database**: Optimized indexes for ball_events
- **Caching**: Redis for match state
- **Scaling**: Horizontal scaling via load balancer

## 🧪 Testing

```bash
pytest tests/ -v --cov=app
```

## 📝 License

MIT License

## 🤝 Contributing

Contributions welcome! Please read CONTRIBUTING.md first.

## 📧 Contact

- Email: support@cricprox.com
- Website: https://cricprox.com
"""