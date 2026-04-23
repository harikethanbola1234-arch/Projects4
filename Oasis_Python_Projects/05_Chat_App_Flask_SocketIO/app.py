from flask import Flask, render_template, request
from flask_socketio import SocketIO, join_room, leave_room, send
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev')
socketio = SocketIO(app, cors_allowed_origins="*")

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('join')
def handle_join(data):
    room = data['room']
    nick = data['nick']
    join_room(room)
    send({'msg': f"{nick} joined {room}."}, to=room)

@socketio.on('leave')
def handle_leave(data):
    room = data['room']
    nick = data['nick']
    leave_room(room)
    send({'msg': f"{nick} left {room}."}, to=room)

@socketio.on('message')
def handle_message(data):
    room = data['room']
    nick = data['nick']
    msg = data['msg']
    send({'nick': nick, 'msg': msg}, to=room)

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5000)
