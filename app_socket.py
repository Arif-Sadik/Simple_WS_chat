import eventlet
eventlet.monkey_patch()

from flask import Flask
from flask_socketio import SocketIO, send

# --- Create Flask app ---
app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret!'
socketio = SocketIO(app, cors_allowed_origins="*")

# --- Optional HTTP route ---
@app.route("/ping")
def ping():
    return {"message": "pong"}

# --- WebSocket handler ---
@socketio.on("message")
def handle_message(msg):
    print(f"Received message: {msg}")
    send(msg, broadcast=True)

# --- Run server ---
if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5000, debug=True)
