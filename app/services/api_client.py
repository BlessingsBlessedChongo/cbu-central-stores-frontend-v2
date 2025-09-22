import requests
from flask import session, current_app
from functools import wraps

class APIClient:
    def __init__(self):
        # Don't access current_app.config during __init__
        self.base_url = None
        self.timeout = 30
    
    def _get_base_url(self):
        # Access config only when needed (during a request)
        if self.base_url is None and current_app:
            self.base_url = current_app.config.get('API_BASE_URL', 'http://localhost:8000')
        return self.base_url or 'http://localhost:8000'
    
    def _get_headers(self, headers=None):
        default_headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        }
        
        # Add authorization token if available
        if 'access_token' in session:
            default_headers['Authorization'] = f'Bearer {session["access_token"]}'
        
        if headers:
            default_headers.update(headers)
        
        return default_headers
    
    def request(self, method, endpoint, **kwargs):
        base_url = self._get_base_url()
        url = f"{base_url}{endpoint}"
        headers = self._get_headers(kwargs.pop('headers', {}))
        
        try:
            response = requests.request(
                method=method,
                url=url,
                headers=headers,
                timeout=self.timeout,
                **kwargs
            )
            
            # Handle authentication errors
            if response.status_code == 401:
                session.clear()
                return None
            
            response.raise_for_status()
            return response.json() if response.content else None
            
        except requests.exceptions.RequestException as e:
            if current_app:
                current_app.logger.error(f"API request failed: {e}")
            return None
    
    def get(self, endpoint, **kwargs):
        return self.request('GET', endpoint, **kwargs)
    
    def post(self, endpoint, **kwargs):
        return self.request('POST', endpoint, **kwargs)
    
    def put(self, endpoint, **kwargs):
        return self.request('PUT', endpoint, **kwargs)
    
    def delete(self, endpoint, **kwargs):
        return self.request('DELETE', endpoint, **kwargs)

# Decorator for API calls
def api_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'access_token' not in session:
            from flask import redirect, url_for
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

# Role-based access decorator
def role_required(required_role):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if 'user' not in session:
                from flask import redirect, url_for, flash
                flash('Please log in first', 'error')
                return redirect(url_for('auth.login'))
            
            user_role = session['user'].get('role')
            if user_role != required_role:
                from flask import redirect, url_for, flash
                flash('You do not have permission to access this page', 'error')
                return redirect(url_for('dashboard.index'))
            
            return f(*args, **kwargs)
        return decorated_function
    return decorator