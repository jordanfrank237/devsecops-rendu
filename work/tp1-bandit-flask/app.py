from flask import Flask, request
import hashlib
import os
import pickle
import subprocess

app = Flask(__name__)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/exec")
def exec_cmd():
    cmd = request.json.get("cmd", "")
    out = subprocess.check_output(cmd, shell=True, text=True)
    return {"output": out}


@app.post("/load-session")
def load_session():
    raw = request.get_data()
    session = pickle.loads(raw)
    return {"user": session.get("user")}


@app.get("/hash")
def hash_value():
    value = request.args.get("value", "")
    return {"md5": hashlib.md5(value.encode("utf-8")).hexdigest()}


@app.get("/read")
def read_file():
    path = request.args.get("path", "")
    if not path:
        return {"error": "missing path"}, 400
    with open(path, "r", encoding="utf-8") as f:
        return {"content": f.read()}


@app.post("/set-debug")
def set_debug():
    os.environ["APP_DEBUG"] = request.json.get("debug", "0")
    return {"debug": os.environ["APP_DEBUG"]}


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
