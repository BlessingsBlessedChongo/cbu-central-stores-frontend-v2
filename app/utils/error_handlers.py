from flask import render_template, request, jsonify, session
from werkzeug.exceptions import HTTPException
import traceback
import logging

def init_error_handlers(app):
    """Initialize error handlers for the application"""
    
    @app.errorhandler(400)
    def bad_request_error(error):
        return render_error_page(400, "Bad Request", "The request was invalid or cannot be served.")
    
    @app.errorhandler(401)
    def unauthorized_error(error):
        if request.path.startswith('/api/'):
            return jsonify({
                'status': 'error',
                'error': 'Authentication required',
                'code': 'UNAUTHORIZED'
            }), 401
        session.clear()
        return render_error_page(401, "Unauthorized", "Please login to access this page.")
    
    @app.errorhandler(403)
    def forbidden_error(error):
        return render_error_page(403, "Forbidden", "You don't have permission to access this resource.")
    
    @app.errorhandler(404)
    def not_found_error(error):
        return render_error_page(404, "Page Not Found", "The page you're looking for doesn't exist.")
    
    @app.errorhandler(500)
    def internal_error(error):
        app.logger.error(f"500 Error: {error}")
        app.logger.error(traceback.format_exc())
        return render_error_page(500, "Internal Server Error", "Something went wrong on our end.")
    
    @app.errorhandler(Exception)
    def handle_exception(error):
        # Pass through HTTP errors
        if isinstance(error, HTTPException):
            return error
        
        # Log the error
        app.logger.error(f"Unhandled Exception: {error}")
        app.logger.error(traceback.format_exc())
        
        # Return JSON response for API calls
        if request.path.startswith('/api/'):
            return jsonify({
                'status': 'error',
                'error': 'Internal server error',
                'code': 'INTERNAL_ERROR'
            }), 500
        
        return render_error_page(500, "Unexpected Error", "An unexpected error occurred.")

def render_error_page(status_code, title, message):
    """Render error page template"""
    return render_template('errors/error.html', 
                         status_code=status_code,
                         title=title,
                         message=message), status_code