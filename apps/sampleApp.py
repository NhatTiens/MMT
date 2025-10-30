# =========================================================
#  sampleApp.py — RESTful app with /login_post API
# =========================================================
import json
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from urllib import parse
from daemon.response import Response
from daemon.httpadapter import LAST_REQUEST
from daemon.weaprous import WeApRous
from datetime import datetime
from db import json_db
import traceback

app = WeApRous()

# Bộ nhớ session tạm (giống dictionary)
SESSIONS = {}
# ==============================================
# 1️⃣  API: Trang chào mừng
# ==============================================
@app.route("/", methods=["GET"])
def home(_):
    return {"message": "Welcome to the RESTful TCP WebApp"}

# @app.route("/user", methods=["GET"])
# def get_user(_):
#     return {"id": 1, "name": "Alice", "email": "alice@example.com"}

@app.route("/echo", methods=["POST"])
def echo(body):
    try:
        data = json.loads(body)
        return {"received": data}
    except json.JSONDecodeError:
        return {"error": "Invalid JSON"}

# ==============================================
# 2️⃣  API: Đăng nhập
# ==============================================
SESSIONS = {}

@app.route("/login_post", methods=["POST"])
def login(body):
    try:
        # Parse body dữ liệu login
        data = json.loads(body)
        username = data.get("username")
        password = data.get("password")
        user = json_db.find_user(username, password)
        if user:
            session_id = str(abs(hash(username + password)))
            SESSIONS[session_id] = username
            json_db.update_session(username, session_id)
            return {
                "status": "success",
                "message": "Login successful",
                "set-cookie": "sessionid={}; ".format(session_id)
            }
        else:
            return {"status": "fail", "message": "Invalid credentials"}

    except Exception as e:
        return {"error": str(e)}
# ==============================================
# 2️⃣  API: USER
# ==============================================
@app.route("/user", methods=["GET"])
def get_user(req):
    # Lấy cookie từ header
    cookies = req.headers.get("Cookie2") or req.headers.get("cookie2", "")
    cookie_dict = dict(
        c.strip().split("=", 1) for c in cookies.split(";") if "=" in c
    )
    session_id = cookie_dict.get("sessionid")

    print("[DEBUG] Cookies:", cookie_dict)
    print("[DEBUG] SESSIONS:", cookies)

    if not json_db.find(session_id):
        return {"status": "fail", "message": "Missing sessionid cookie"}

    user = json_db.get_user_by_session(session_id)
    if user:
        print("[DEBUG] Found user:", user)
        return {"status": "success", "user": user}
    else:
        return {"status": "fail", "message": "Invalid session"}




# ==============================================
# 3️⃣  API: Hello
# ==============================================
@app.route("/hello", methods=["GET"])
def hello(headers=None, body=None):
    return {"message": "Hello from the sampleApp!"}

# ==============================================
# 4️⃣  Run app
# ==============================================
if __name__ == "__main__":
    app.prepare_address("0.0.0.0", 8000)
    app.run()
