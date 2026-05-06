import requests
from models import Notification
from heap_manager import TopNHeap

API_URL = "http://20.207.122.201/evaluation-service/notifications"

heap = TopNHeap(10)

def fetch_and_process():
    try:
        response = requests.get(API_URL)
        data = response.json()

        print("DEBUG:", data)

        for item in data.get("notifications", []):
            notif = Notification(item)
            heap.add(notif)

    except Exception as e:
        print("Error:", e)


def get_top_notifications():
    return [
        {
            "id": n.id,
            "type": n.type,
            "message": n.message,
            "timestamp": str(n.timestamp)
        }
        for n in heap.get_all()
    ]