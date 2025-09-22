from flask import Blueprint, render_template
from requests import request
from app.services.api_client import APIClient, api_required

stocks_bp = Blueprint('stocks', __name__, url_prefix='/stocks')

def get_api_client():
    return APIClient()

@stocks_bp.route('/')
@api_required
def list_stocks():
    api_client = get_api_client()
    
    category_filter = request.args.get('category')
    location_filter = request.args.get('location')
    
    params = {}
    if category_filter:
        params['category'] = category_filter
    if location_filter:
        params['location'] = location_filter
    
    stocks = api_client.get('/api/stocks/', params=params) or []
    return render_template('stocks/list.html', stocks=stocks)