from flask import Blueprint, flash, redirect, render_template, jsonify, session, url_for
from requests import request
from app.services.blockchain_service import BlockchainService
from app.services.api_client import api_required, role_required

blockchain_bp = Blueprint('blockchain', __name__, url_prefix='/blockchain')
blockchain_service = BlockchainService()

@blockchain_bp.route('/status')
@api_required
@role_required('admin', 'stores_manager')  # Only certain roles can view blockchain status
def status():
    """Display blockchain connection status"""
    response = blockchain_service.get_blockchain_status()
    status_data = response.get('data', {}) if response and response.get('status') == 'success' else {}
    
    return render_template('blockchain/status.html', status=status_data)

@blockchain_bp.route('/transactions')
@api_required
@role_required('admin', 'stores_manager')
def transactions():
    """View blockchain transactions"""
    request_id = request.args.get('request_id')
    
    response = blockchain_service.get_transaction_history(request_id)
    transactions = response.get('data', []) if response and response.get('status') == 'success' else []
    
    return render_template('blockchain/transactions.html', 
                         transactions=transactions, 
                         request_id=request_id)

@blockchain_bp.route('/process-events', methods=['POST'])
@api_required
@role_required('admin')  # Only admin can manually process events
def process_events():
    """Manually process blockchain events"""
    response = blockchain_service.process_blockchain_events()
    
    if response and response.get('status') == 'success':
        flash('Blockchain events processed successfully', 'success')
    else:
        error_msg = response.get('error', 'Failed to process events') if response else 'Processing failed'
        flash(f'Error: {error_msg}', 'error')
    
    return redirect(url_for('blockchain.status'))

@blockchain_bp.route('/verify/<resource_type>/<resource_id>')
@api_required
def verify_resource(resource_type, resource_id):
    """Verify a resource on blockchain (API endpoint)"""
    response = blockchain_service.verify_on_blockchain(resource_type, resource_id)
    
    return jsonify(response)

@blockchain_bp.route('/contract')
@api_required
@role_required('admin', 'stores_manager')
def contract_info():
    """View smart contract information"""
    response = blockchain_service.get_contract_info()
    contract_info = response.get('data', {}) if response and response.get('status') == 'success' else {}
    
    return render_template('blockchain/contract.html', contract_info=contract_info)