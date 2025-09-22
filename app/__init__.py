from flask import Flask
from flask_session import Session

def create_app(config_class='config.Config'):
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(config_class)
    
    # Initialize extensions
    Session(app)
    
    # Register blueprints
    from app.routes.auth import auth_bp
    from app.routes.dashboard import dashboard_bp
    from app.routes.requests import requests_bp
    from app.routes.stocks import stocks_bp
    from app.routes.approvals import approvals_bp
    from app.routes.notifications import notifications_bp
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(requests_bp)
    app.register_blueprint(stocks_bp)
    app.register_blueprint(approvals_bp)
    app.register_blueprint(notifications_bp)
    
    # Register template filters
    from app.utils.helpers import format_datetime
    app.jinja_env.filters['format_datetime'] = format_datetime
    
    return app