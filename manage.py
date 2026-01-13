MANAGE_PY = """
#!/usr/bin/env python3
'''
Database Management Script
==========================
Usage:
    python manage.py db init
    python manage.py db migrate
    python manage.py db upgrade
'''

from flask_migrate import Migrate, MigrateCommand
from flask_script import Manager
from app import create_app, db
import os

app = create_app(os.getenv('FLASK_ENV', 'development'))
migrate = Migrate(app, db)
manager = Manager(app)

manager.add_command('db', MigrateCommand)

@manager.command
def seed():
    '''Seed the database with sample data'''
    from app.utils.seed_data import seed_database
    seed_database()
    print('✅ Database seeded successfully')

@manager.command
def test():
    '''Run unit tests'''
    import pytest
    pytest.main(['tests/', '-v'])

if __name__ == '__main__':
    manager.run()
"""