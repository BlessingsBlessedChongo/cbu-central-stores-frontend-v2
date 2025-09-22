from .api_client import APIClient
from flask import session

class AuthService:
    def __init__(self):
        # Initialize without accessing config
        self.api_client = APIClient()
    
    def login(self, username, password):
        data = {
            'username': username,
            'password': password
        }
        response = self.api_client.post('/api/auth/login/', json=data)
        return response
    
    def register(self, user_data):
        response = self.api_client.post('/api/auth/register/', json=user_data)
        return response
    
    def get_current_user(self):
        response = self.api_client.get('/api/auth/me/')
        return response
    
    def logout(self):
        response = self.api_client.post('/api/auth/logout/')
        session.clear()
        return response
    
    def get_all_users(self):
        response = self.api_client.get('/api/auth/users/')
        return response

# Create instance without initializing config-dependent parts
auth_service = AuthService()