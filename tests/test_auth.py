import unittest
from app import create_app
from app.services.auth_service import AuthService
from flask import session

class AuthTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app('testing')
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()
        self.auth_service = AuthService()
        self.auth_service.initialize()

    def test_login_success(self):
        # Mock API response
        with self.app.app_context():
            response = self.client.post('/auth/login', data={
                'username': 'testuser',
                'password': 'testpass'
            }, follow_redirects=True)
            self.assertEqual(response.status_code, 200)
            self.assertIn('access_token', session)

    def test_login_failure(self):
        with self.app.app_context():
            response = self.client.post('/auth/login', data={
                'username': 'wronguser',
                'password': 'wrongpass'
            })
            self.assertEqual(response.status_code, 200)
            self.assertIn(b'Login failed', response.data)

    def test_logout(self):
        with self.app.app_context():
            with self.client.session_transaction() as sess:
                sess['access_token'] = 'fake_token'
            response = self.client.get('/auth/logout', follow_redirects=True)
            self.assertEqual(response.status_code, 200)
            self.assertNotIn('access_token', session)

if __name__ == '__main__':
    unittest.main()