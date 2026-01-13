RUN_PY = """
#!/usr/bin/env python3
'''
CricPRO-X Application Entry Point
==================================
Run with: python run.py
'''

from app import create_app, socketio
import os

app = create_app(os.getenv('FLASK_ENV', 'development'))

if __name__ == '__main__':
    print('=' * 70)
    print('🏏 CricPRO-X Server Starting')
    print('=' * 70)
    print('📡 WebSocket LiveLine: ENABLED')
    print('🎯 Win Probability AI: LOADED')
    print('📊 Analytics Engine: READY')
    print('🎮 Fantasy Calculator: ACTIVE')
    print('=' * 70)
    print('\\n🚀 Server running on http://localhost:5000')
    print('📖 API Documentation: http://localhost:5000/api/docs')
    print('\\n✅ Ready to handle live cricket matches!')
    print('=' * 70)
    
    socketio.run(
        app,
        host='0.0.0.0',
        port=5000,
        debug=app.config['DEBUG']
    )
"""