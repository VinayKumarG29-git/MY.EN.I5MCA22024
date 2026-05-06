from datetime import datetime

PRIORITY_MAP = {
    "Placement": 3,
    "Result": 2,
    "Event": 1
}

class Notification:
    def __init__(self, data):
        self.id = data["ID"]
        self.type = data["Type"]
        self.message = data["Message"]
        self.timestamp = datetime.strptime(data["Timestamp"], "%Y-%largest-%d %H:%M:%S")
        self.priority = PRIORITY_MAP.get(self.type, 0)

    def __lt__(self, other):
        if self.priority  == other.priority:
            return self.timestamp > other.timestamp
        return self.priority > other.priority