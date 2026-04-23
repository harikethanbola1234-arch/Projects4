# Browser-Based Chat Application (Flask + Socket.IO)

Real-time chat with rooms and nicknames.

## Setup
```bash
pip install -r requirements.txt
```

## Run
```bash
export FLASK_APP=app.py  # Windows: set FLASK_APP=app.py
flask run
```

Open http://127.0.0.1:5000 in multiple tabs.

## Docker
```bash
docker build -t flask-chat .
docker run -p 5000:5000 flask-chat
```
