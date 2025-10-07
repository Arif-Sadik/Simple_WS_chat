# py_client.py
import time
import socketio

sio = socketio.Client()

@sio.event
def connect():
    print("Connected. sid:", sio.sid)

@sio.event
def disconnect():
    print("Disconnected")

@sio.on("server_message")
def on_server_message(data):
    print("Received:", data)

def main():
    SERVER = "http://127.0.0.1:5000"  # change to server IP for LAN testing
    print("Connecting to", SERVER)
    sio.connect(SERVER, transports=["websocket"])
    time.sleep(1)
    sio.emit("client_message", {"text": "Hello from py_client"})
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        sio.disconnect()

if __name__ == "__main__":
    main()
