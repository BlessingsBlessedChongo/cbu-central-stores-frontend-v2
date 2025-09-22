from .api_client import APIClient

class BlockchainService:
    def __init__(self):
        self.api_client = APIClient()
    
    def get_blockchain_status(self):
        """Get blockchain connection status"""
        response = self.api_client.get('/api/blockchain/status/')
        return response
    
    def process_blockchain_events(self):
        """Process pending blockchain events"""
        response = self.api_client.post('/api/blockchain/process-events/')
        return response
    
    def get_transaction_history(self, request_id=None):
        """Get blockchain transaction history"""
        endpoint = '/api/blockchain/transactions/'
        if request_id:
            endpoint = f'/api/blockchain/transactions/?request_id={request_id}'
        
        response = self.api_client.get(endpoint)
        return response
    
    def verify_on_blockchain(self, resource_type, resource_id):
        """Verify resource on blockchain"""
        endpoint = f'/api/blockchain/verify/{resource_type}/{resource_id}/'
        response = self.api_client.get(endpoint)
        return response
    
    def get_contract_info(self):
        """Get smart contract information"""
        response = self.api_client.get('/api/blockchain/contract/')
        return response