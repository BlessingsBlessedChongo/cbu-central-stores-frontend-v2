from functools import wraps
from flask import session, redirect, url_for, flash, request, jsonify
import logging

def handle_api_errors(f):
    """Decorator to handle API errors gracefully"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        try:
            return f(*args, **kwargs)
        except Exception as e:
            logging.error(f"API Error in {f.__name__}: {str(e)}")
            
            if request.is_json:
                return jsonify({
                    'status': 'error',
                    'error': 'Internal server error',
                    'code': 'INTERNAL_ERROR'
                }), 500
            
            flash('An error occurred while processing your request', 'error')
            return redirect(url_for('dashboard.index'))
    return decorated_function

def validate_json(schema):
    """Decorator to validate JSON request data"""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not request.is_json:
                return jsonify({
                    'status': 'error',
                    'error': 'Request must be JSON',
                    'code': 'INVALID_CONTENT_TYPE'
                }), 400
            
            data = request.get_json()
            errors = schema.validate(data) if schema else {}
            
            if errors:
                return jsonify({
                    'status': 'error',
                    'error': 'Validation failed',
                    'details': errors,
                    'code': 'VALIDATION_ERROR'
                }), 400
            
            return f(*args, **kwargs)
        return decorated_function
    return decorator

def cache_control(max_age=0, must_revalidate=True):
    """Decorator to set cache control headers"""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            response = f(*args, **kwargs)
            if not hasattr(response, 'headers'):
                return response
            
            response.headers['Cache-Control'] = f'max-age={max_age}'
            if must_revalidate:
                response.headers['Cache-Control'] += ', must-revalidate'
            
            return response
        return decorated_function
    return decorator