from flask import Blueprint, render_template, request, jsonify, session, flash, redirect, url_for
from app.services.api_client import APIClient, api_required
from app.services.websocket_service import WebSocketService

notifications_bp = Blueprint('notifications', __name__, url_prefix='/notifications')
api_client = APIClient()
websocket_service = WebSocketService()

@notifications_bp.route('/')
@api_required
def index():
    websocket_service.initialize()
@api_required
def list_notifications():
    """List user notifications with filtering"""
    unread_only = request.args.get('unread') == 'true'
    notification_type = request.args.get('type')
    
    endpoint = '/api/notifications/'
    params = {}
    
    if unread_only:
        params['unread'] = 'true'
    if notification_type:
        params['type'] = notification_type
    
    response = api_client.get(endpoint, params=params)
    notifications = response.get('data', []) if response and response.get('status') == 'success' else []
    
    return render_template('notifications/list.html', 
                         notifications=notifications,
                         filters=request.args)

@notifications_bp.route('/<notification_id>/read', methods=['POST'])
@api_required
def mark_as_read(notification_id):
    """Mark notification as read"""
    response = api_client.post(f'/api/notifications/{notification_id}/read/')
    
    if response and response.get('status') == 'success':
        # Also send WebSocket message if connected
        try:
            websocket_service.send_message('mark_as_read', {'notification_id': notification_id})
        except:
            pass  # Silent fail if WS not connected
        
        if request.is_json:
            return jsonify({'status': 'success'})
        flash('Notification marked as read', 'success')
    else:
        if request.is_json:
            return jsonify({'status': 'error', 'error': 'Failed to mark as read'}), 400
        flash('Failed to mark notification as read', 'error')
    
    return redirect(url_for('notifications.list_notifications'))

@notifications_bp.route('/read-all', methods=['POST'])
@api_required
def mark_all_read():
    """Mark all notifications as read"""
    response = api_client.post('/api/notifications/read-all/')
    
    if response and response.get('status') == 'success':
        # Also send WebSocket message if connected
        try:
            websocket_service.send_message('mark_all_read', {})
        except:
            pass  # Silent fail if WS not connected
        
        flash('All notifications marked as read', 'success')
    else:
        flash('Failed to mark notifications as read', 'error')
    
    return redirect(url_for('notifications.list_notifications'))

@notifications_bp.route('/preferences', methods=['GET', 'POST'])
@api_required
def notification_preferences():
    """Manage notification preferences"""
    if request.method == 'POST':
        preferences_data = {
            'email_enabled': request.form.get('email_enabled') == 'true',
            'push_enabled': request.form.get('push_enabled') == 'true',
            'websocket_enabled': request.form.get('websocket_enabled') == 'true',
            'low_stock_alerts': request.form.get('low_stock_alerts') == 'true',
            'approval_alerts': request.form.get('approval_alerts') == 'true',
            'delivery_alerts': request.form.get('delivery_alerts') == 'true',
            'damage_alerts': request.form.get('damage_alerts') == 'true',
            'reminder_alerts': request.form.get('reminder_alerts') == 'true',
            'system_alerts': request.form.get('system_alerts') == 'true'
        }
        
        response = api_client.put('/api/notification-preferences/', json=preferences_data)
        
        if response and response.get('status') == 'success':
            flash('Notification preferences updated successfully!', 'success')
        else:
            error_msg = response.get('error', 'Failed to update preferences') if response else 'Update failed'
            flash(f'Error: {error_msg}', 'error')
        
        return redirect(url_for('notifications.notification_preferences'))
    
    else:
        response = api_client.get('/api/notification-preferences/')
        preferences = response.get('data', {}) if response and response.get('status') == 'success' else {}
        
        return render_template('notifications/preferences.html', preferences=preferences)

@notifications_bp.route('/websocket-test')
@api_required
def websocket_test():
    """Test WebSocket connection"""
    return render_template('notifications/websocket_test.html')