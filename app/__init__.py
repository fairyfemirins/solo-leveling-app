from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_bootstrap import Bootstrap5

# Initialize extensions
db = SQLAlchemy()
bootstrap = Bootstrap5()


def create_app():
    app = Flask(__name__)
    app.config.from_pyfile('../config.py')

    # Initialize extensions
    db.init_app(app)
    bootstrap.init_app(app)

    # Register blueprints
    from app.routes import main
    app.register_blueprint(main)

    # Create database tables
    with app.app_context():
        db.create_all()

    return app