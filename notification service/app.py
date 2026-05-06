from flask import Flask, jsonify
from service import fetch_and_process, get_top_notifications
from middleware import logging_middleware

app = Flask(__name__)

logging_middleware(app)

@app.route("/")
def home():
    return "Notification Service is running 🚀"

@app.route("/notifications/fetch", methods=["GET"])
def fetch_notifications():
    fetch_and_process()
    return jsonify({"message": "Notifications fetched & processed"})

@app.route("/notifications/top", methods=["GET"])
def top_notifications():
    data = get_top_notifications()
    return jsonify({"top_notifications": data})

if __name__  =="__main__":
    app.run(debug=True)