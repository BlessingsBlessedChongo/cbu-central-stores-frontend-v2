import json
import websocket
from threading import Thread
from flask import session, current_app

class WebSocketService:
    def __init__(self):
        self.ws = None
        self.connected = False
        self.callbacks = {}
    
    def _get_ws_base_url(self):
        if current_app:
            ws_url = current_app.config.get('WS_BASE_URL', 'http://localhost:8000').replace('http', 'ws')
            return ws_url
        return 'ws://localhost:8000'
    
    def connect(self, on_message=None, on_error=None, on_close=None):
        if 'access_token' not in session:
            return False
        
        ws_url = self._get_ws_base_url()
        token = session['access_token']
        
        def on_open(ws):
            self.connected = True
            if current_app:
                current_app.logger.info("WebSocket connection established")
        
        def on_message_wrapper(ws, message):
            try:
                data = json.loads(message)
                if on_message:
                    on_message(data)
                
                # Trigger specific callbacks
                if 'type' in data and data['type'] in self.callbacks:
                    for callback in self.callbacks[data['type']]:
                        callback(data)
            except json.JSONDecodeError:
                if current_app:
                    current_app.logger.error("Invalid JSON message from WebSocket")
        
        self.ws = websocket.WebSocketApp(
            f"{ws_url}/ws/notifications/?token={token}",
            on_open=on_open,
            on_message=on_message_wrapper,
            on_error=on_error,
            on_close=on_close
        )
        
        # Start WebSocket in background thread
        self.wst = Thread(target=self.ws.run_forever)
        self.wst.daemon = True
        self.wst.start()
        
        return True
    
    def disconnect(self):
        if self.ws:
            self.ws.close()
        self.connected = False
    
    def add_callback(self, message_type, callback):
        if message_type not in self.callbacks:
            self.callbacks[message_type] = []
        self.callbacks[message_type].append(callback)
    
    def remove_callback(self, message_type, callback):
        if message_type in self.callbacks and callback in self.callbacks[message_type]:
            self.callbacks[message_type].remove(callback)