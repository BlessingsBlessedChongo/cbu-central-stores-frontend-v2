from flask import Blueprint, render_template, request, flash, session, redirect, url_for
from app.services.api_client import APIClient, api_required

requests_bp = Blueprint('requests', __name__, url_prefix='/requests')

def get_api_client():
    return APIClient()

@requests_bp.route('/')
@api_required
def list_requests():
    api_client = get_api_client()
    
    status_filter = request.args.get('status')
    priority_filter = request.args.get('priority')
    
    endpoint = '/api/requests/'
    params = {}
    if status_filter:
        params['status'] = status_filter
    if priority_filter:
        params['priority'] = priority_filter
    
    response = api_client.get(endpoint, params=params)
    requests = response if response else []
    
    return render_template('requests/list.html', requests=requests)

@requests_bp.route('/create', methods=['GET', 'POST'])
@api_required
def create_request():
    api_client = get_api_client()
    
    if request.method == 'POST':
        request_data = {
            'item': request.form.get('item'),
            'quantity': int(request.form.get('quantity', 0)),
            'priority': request.form.get('priority'),
            'reason': request.form.get('reason'),
            'status': 'PENDING',
            'requester_id': session['user']['username'],
            'department': session['user']['department']
        }
        
        response = api_client.post('/api/requests/', json=request_data)
        if response:
            flash('Request created successfully!', 'success')
            return redirect(url_for('requests.list_requests'))
        else:
            flash('Failed to create request', 'error')
    
    return render_template('requests/create.html')

@requests_bp.route('/<request_id>')
@api_required
def view_request(request_id):
    api_client = get_api_client()
    
    request_details = api_client.get(f'/api/requests/{request_id}/details/')
    if not request_details:
        flash('Request not found', 'error')
        return redirect(url_for('requests.list_requests'))
    
    return render_template('requests/view.html', request_data=request_details)