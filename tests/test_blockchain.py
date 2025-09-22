import unittest
from app import create_app
from app.services.blockchain_service import BlockchainService

class BlockchainTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app('testing')
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()
        self.blockchain_service = BlockchainService()
        self.blockchain_service.initialize()

    def test_blockchain_status(self):
        with self.app.app_context():
            with self.client.session_transaction() as sess:
                sess['access_token'] = 'fake_token'
                sess['user_role'] = 'admin'
            response = self.client.get('/blockchain/status')
            self.assertEqual(response.status_code, 200)

    def test_transaction_history(self):
        with self.app.app_context():
            with self.client.session_transaction() as sess:
                sess['access_token'] = 'fake_token'
                sess['user_role'] = 'admin'
            response = self.client.get('/blockchain/transactions')
            self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()