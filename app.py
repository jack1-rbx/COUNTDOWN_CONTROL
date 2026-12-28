from datetime import datetime
from flask import Flask, jsonify, render_template, request
from pathlib import Path
import os
import threading
import time
from flask_cors import CORS

ROOT = Path(__file__).resolve().parent
app = Flask(__name__)
CORS(app, resources={
    r"/api/*": {
        "origins": "*",
        "methods": ["GET", "POST", "OPTIONS"],
        "allow_headers": ["Content-Type"]
    }
})

state_lock = threading.Lock()
state = {
    "mode": "idle",
    "end_at": None,
    "duration": None,
    "finished": False,
    "message": "READY",
    "is_newyear": False,
}

def countdown_monitor():
    while True:
        with state_lock:
            if state["mode"] in ("countdown", "newyear") and state["end_at"] is not None:
                if time.time() >= state["end_at"] and not state["finished"]:
                    state["finished"] = True
                    state["mode"] = "finished"
                    state["message"] = "HAPPY NEW YEAR!" if state.get("is_newyear", False) else "FINISHED"
        time.sleep(0.05)

@app.get("/")
def control():
    return render_template("control.html")

@app.get("/display")
def display():
    return render_template("display.html")

@app.get("/api/state")
def get_state():
    with state_lock:
        result = dict(state)
    result["server_time"] = time.time()
    return jsonify(result)

@app.post("/api/start")
def start_countdown():
    data = request.get_json(silent=True) or {}
    mode = data.get("mode")
    now = datetime.now().astimezone()

    if mode == "newyear":
        target_year = now.year + 1
        target = now.replace(year=target_year, month=1, day=1, hour=0, minute=0, second=0, microsecond=0)
        end_at = target.timestamp()
        duration = None
        message = "NEW YEAR"
        is_newyear = True
    elif mode == "test_newyear":
        duration = 5
        end_at = time.time() + duration
        message = "NEW YEAR"
        is_newyear = True
    else:
        try:
            duration = int(data.get("seconds"))
        except (TypeError, ValueError):
            return jsonify({"error": "Invalid countdown duration"}), 400

        if duration not in (5, 10, 20, 30, 60):
            return jsonify({"error": "Unsupported countdown duration"}), 400

        end_at = time.time() + duration
        message = "GET READY"
        is_newyear = False

    with state_lock:
        state.update({
            "mode": "newyear" if is_newyear else "countdown",
            "end_at": end_at,
            "duration": duration,
            "finished": False,
            "message": message,
            "is_newyear": is_newyear,
        })

    return jsonify({"ok": True})

@app.post("/api/stop")
def stop_countdown():
    with state_lock:
        state.update({
            "mode": "idle",
            "end_at": None,
            "duration": None,
            "finished": False,
            "message": "READY",
            "is_newyear": False,
        })
    return jsonify({"ok": True})

if __name__ == "__main__":
    threading.Thread(target=countdown_monitor, daemon=True).start()
    host = os.environ.get("HOST", "0.0.0.0")
    port = int(os.environ.get("PORT", "6805"))
    print(f"Countdown control: http://192.168.0.51:{port}")
    app.run(host=host, port=port, threaded=True)
