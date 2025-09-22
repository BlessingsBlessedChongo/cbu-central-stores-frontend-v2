from flask import Blueprint, render_template, session
from app.services.api_client import APIClient, api_required, role_required

dashboard_bp = Blueprint('dashboard', __name__)

def get_api_client():
    return APIClient()

@dashboard_bp.route('/')
@dashboard_bp.route('/dashboard')
@api_required
def index():
    api_client = get_api_client()
    
    # Get user-specific data for dashboard
    user_requests = api_client.get('/api/requests/') or []
    
    # Get pending approvals if user has approval permissions
    pending_approvals = []
    user_role = session.get('user', {}).get('role')
    if user_role in ['admin', 'stores_manager', 'procurement', 'cfo']:
        pending_approvals = api_client.get('/api/approvals/pending/') or []
    
    # Get notifications
    notifications = api_client.get('/api/notifications/?unread=true') or []
    
    return render_template('dashboard/index.html', 
                         requests=user_requests,
                         pending_approvals=pending_approvals,
                         notifications=notifications)

@dashboard_bp.route('/admin')
@api_required
@role_required('admin')
def admin_dashboard():
    api_client = get_api_client()
    
    # Admin-specific data
    all_users = api_client.get('/api/auth/users/') or []
    all_requests = api_client.get('/api/requests/') or []
    low_stock_alerts = api_client.get('/api/stocks/alerts/low-stock/') or []
    
    return render_template('dashboard/admin.html',
                         users=all_users,
                         requests=all_requests,
                         low_stock_alerts=low_stock_alerts)