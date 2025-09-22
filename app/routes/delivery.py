from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from app.services.api_client import api_required, role_required
from app.services.auth_service import AuthService
from app.forms import DeliveryForm, DamageReportForm

delivery_bp = Blueprint('delivery', __name__, url_prefix='/delivery')
auth_service = AuthService()

@delivery_bp.route('/')
@api_required
@role_required('admin', 'stores_manager')
def index():
    auth_service.initialize()
    response = auth_service.api_client.get('/api/deliveries/')
    deliveries = response.get('data', []) if response.get('status') == 'success' else []
    return render_template('delivery/list.html', deliveries=deliveries)

@delivery_bp.route('/create', methods=['GET', 'POST'])
@api_required
@role_required('admin', 'stores_manager')
def create_delivery():
    auth_service.initialize()
    form = DeliveryForm()
    response = auth_service.api_client.get('/api/stocks/')
    stocks = response.get('data', []) if response.get('status') == 'success' else []
    form.stock_id.choices = [(stock['id'], f"{stock['item_name']} ({stock['current_quantity']} available)") for stock in stocks]
    
    if form.validate_on_submit():
        delivery_data = {
            'stock_id': form.stock_id.data,
            'quantity': form.quantity.data,
            'destination': form.destination.data,
            'delivery_date': form.delivery_date.data.isoformat(),
            'notes': form.notes.data
        }
        response = auth_service.api_client.post('/api/deliveries/', json=delivery_data)
        if response.get('status') == 'success':
            flash('Delivery created successfully', 'success')
            return redirect(url_for('delivery.index'))
        else:
            flash(f'Failed to create delivery: {response.get("error", "Unknown error")}', 'error')
    
    return render_template('delivery/create.html', form=form, stocks=stocks)

@delivery_bp.route('/damage-report', methods=['GET', 'POST'])
@api_required
@role_required('admin', 'stores_manager')
def damage_report():
    auth_service.initialize()
    form = DamageReportForm()
    response = auth_service.api_client.get('/api/stocks/')
    stocks = response.get('data', []) if response.get('status') == 'success' else []
    form.stock_id.choices = [(stock['id'], f"{stock['item_name']} ({stock['current_quantity']} available)") for stock in stocks]
    
    if form.validate_on_submit():
        report_data = {
            'stock_id': form.stock_id.data,
            'quantity_damaged': form.quantity_damaged.data,
            'description': form.description.data,
            'reported_date': form.reported_date.data.isoformat()
        }
        response = auth_service.api_client.post('/api/damage-reports/', json=report_data)
        if response.get('status') == 'success':
            flash('Damage report submitted successfully', 'success')
            return redirect(url_for('delivery.index'))
        else:
            flash(f'Failed to submit damage report: {response.get("error", "Unknown error")}', 'error')
    
    return render_template('delivery/damage_report.html', form=form, stocks=stocks)