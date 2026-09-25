from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from src.config_db.db import Config_db
from flask_cors import CORS

db = SQLAlchemy()
migrate = Migrate()

def create_app(config_class=Config_db):
    app = Flask(__name__)
    app.json.sort_keys = False
    app.config.from_object(config_class)
    db.init_app(app)
    migrate.init_app(app, db)
    
    from .route import init_routes
    init_routes(app)

    CORS(app)

    return app
