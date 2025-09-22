import logging
import os
from logging.handlers import RotatingFileHandler
from flask import Flask

def configure_logging(app: Flask) -> None:
    """Configure logging for the Flask application."""
    # Ensure logs directory exists
    log_dir = os.path.join(app.instance_path, 'logs')
    os.makedirs(log_dir, exist_ok=True)
    
    # Configure file handler
    log_file = os.path.join(log_dir, 'app.log')
    file_handler = RotatingFileHandler(log_file, maxBytes=10_000_000, backupCount=5)
    file_handler.setLevel(logging.INFO)
    
    # Configure logging format
    formatter = logging.Formatter(
        '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
    )
    file_handler.setFormatter(formatter)
    
    # Configure console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.DEBUG)
    console_handler.setFormatter(formatter)
    
    # Add handlers to app logger
    app.logger.handlers.clear()  # Clear existing handlers to avoid duplicates
    app.logger.addHandler(file_handler)
    app.logger.addHandler(console_handler)
    app.logger.setLevel(logging.DEBUG)
    
    app.logger.info('Logging configured successfully')