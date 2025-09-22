from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from app.services.auth_service import AuthService

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

# Create service instance inside function to avoid import-time issues
def get_auth_service():
    return AuthService()

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    auth_service = get_auth_service()
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        response = auth_service.login(username, password)
        if response and 'access' in response:
            session['access_token'] = response['access']
            session['refresh_token'] = response['refresh']
            session['user'] = response['user']
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard.index'))
        else:
            flash('Invalid credentials', 'error')
    
    return render_template('auth/login.html')

@auth_bp.route('/logout')
def logout():
    auth_service = get_auth_service()
    auth_service.logout()
    flash('Logged out successfully', 'success')
    return redirect(url_for('auth.login'))