from flask import Blueprint, render_template, request, jsonify, session, flash, redirect, url_for
from app.services.api_client import APIClient, api_required, role_required
from app.services.blockchain_service import BlockchainService

approvals_bp = Blueprint('approvals', __name__, url_prefix='/approvals')
api_client = APIClient()
blockchain_service = BlockchainService()

@approvals_bp.route('/pending')
@api_required
@role_required('admin', 'stores_manager', 'procurement', 'cfo')  # Approval roles
def pending_approvals():
    """List pending approvals for the current user"""
    response = api_client.get('/api/approvals/pending/')
    pending_approvals = response.get('data', []) if response and response.get('status') == 'success' else []
    
    return render_template('approvals/pending.html', approvals=pending_approvals)

@approvals_bp.route('/request/<request_id>/stage/<stage_id>', methods=['GET', 'POST'])
@api_required
@role_required('admin', 'stores_manager', 'procurement', 'cfo')
def approve_request(request_id, stage_id):
    """Approve or reject a request at specific stage"""
    if request.method == 'GET':
        # Get request details for display
        request_response = api_client.get(f'/api/requests/{request_id}/details/')
        request_data = request_response.get('data') if request_response and request_response.get('status') == 'success' else None
        
        if not request_data:
            flash('Request not found', 'error')
            return redirect(url_for('approvals.pending_approvals'))
        
        # Find the specific stage
        current_stage = None
        for stage in request_data.get('approval_stages', []):
            if str(stage['id']) == stage_id:
                current_stage = stage
                break
        
        if not current_stage:
            flash('Approval stage not found', 'error')
            return redirect(url_for('approvals.pending_approvals'))
        
        return render_template('approvals/approve.html', 
                             request_data=request_data, 
                             current_stage=current_stage)
    
    elif request.method == 'POST':
        # Process approval/rejection
        approval_data = {
            'approved': request.form.get('action') == 'approve',
            'reason': request.form.get('reason', ''),
            'comments': request.form.get('comments', '')
        }
        
        response = api_client.post(
            f'/api/requests/{request_id}/approve/{stage_id}/', 
            json=approval_data
        )
        
        if response and response.get('status') == 'success':
            action = "approved" if approval_data['approved'] else "rejected"
            flash(f'Request {action} successfully!', 'success')
            
            # Verify on blockchain after approval
            if approval_data['approved']:
                verify_approval_on_blockchain(request_id, stage_id)
                
            return redirect(url_for('approvals.pending_approvals'))
        else:
            error_msg = response.get('error', 'Approval failed') if response else 'Approval process failed'
            flash(f'Error: {error_msg}', 'error')
            return redirect(url_for('approvals.approve_request', request_id=request_id, stage_id=stage_id))

@approvals_bp.route('/history/<request_id>')
@api_required
def approval_history(request_id):
    """View approval history for a request"""
    response = api_client.get(f'/api/requests/{request_id}/history/')
    history = response.get('data', []) if response and response.get('status') == 'success' else []
    
    # Get request details
    request_response = api_client.get(f'/api/requests/{request_id}/')
    request_data = request_response.get('data') if request_response and request_response.get('status') == 'success' else None
    
    return render_template('approvals/history.html', 
                         history=history, 
                         request=request_data)

@approvals_bp.route('/my-approvals')
@api_required
def my_approvals_history():
    """View current user's approval history"""
    user_id = session.get('user', {}).get('username')
    all_requests_response = api_client.get('/api/requests/')
    all_requests = all_requests_response.get('data', []) if all_requests_response and all_requests_response.get('status') == 'success' else []
    
    # Filter requests where user was involved in approval
    user_approvals = []
    for req in all_requests:
        history_response = api_client.get(f'/api/requests/{req["id"]}/history/')
        history = history_response.get('data', []) if history_response and history_response.get('status') == 'success' else []
        
        for approval in history:
            if approval.get('approver_name') == user_id:
                user_approvals.append({
                    'request': req,
                    'approval': approval
                })
    
    return render_template('approvals/my_approvals.html', approvals=user_approvals)

def verify_approval_on_blockchain(request_id, stage_id):
    """Verify approval on blockchain"""
    try:
        blockchain_service.verify_on_blockchain('approval', f"{request_id}_{stage_id}")
    except Exception as e:
        from flask import current_app
        current_app.logger.error(f"Blockchain verification failed for approval {request_id}_{stage_id}: {e}")