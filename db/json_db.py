import json
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "db.json")

def load_db():
    """Đọc dữ liệu người dùng từ file JSON"""
    if not os.path.exists(DB_PATH):
        return {"users": []}
    with open(DB_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def find_user(username, password):
    """Tìm user trong database"""
    data = load_db()
    for u in data["users"]:
        if u["username"] == username and u["password"] == password:
            return True
    return False

def update_session(username, sessionid):
    """Cập nhật sessionid của user"""
    data = load_db()
    for u in data["users"]:
        if u["username"] == username:
            u["sessionid"] = sessionid
            break
    with open(DB_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def get_user_by_session(sessionid):
    """Tìm user theo sessionid"""
    data = load_db()
    for u in data["users"]:
        if u["sessionid"] == sessionid:
            return u
    return None
def find(sessionid):
    """Tìm user theo sessionid"""
    data = load_db()
    for u in data["users"]:
        if u["sessionid"] == sessionid:
            return True
    return False