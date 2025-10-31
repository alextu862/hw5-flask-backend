from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # allow React/GitHub Pages to call this

# 👇 this makes the Heroku "Open app" button show something nice
@app.route("/", methods=["GET"])
def home():
    return "✅ Flask HW5 backend is running on Heroku."

@app.route("/checkin", methods=["GET"])
def check_in():
    project_id = request.args.get("projectId") or request.args.get("projectid")
    qty = request.args.get("qty", type=int)
    return jsonify({
        "projectId": project_id,
        "qty": qty,
        "message": f"{qty} hardware checked in"
    })

@app.route("/checkout", methods=["GET"])
def check_out():
    project_id = request.args.get("projectId") or request.args.get("projectid")
    qty = request.args.get("qty", type=int)
    return jsonify({
        "projectId": project_id,
        "qty": qty,
        "message": f"{qty} hardware checked out"
    })

@app.route("/joinProject/<project_id>", methods=["GET"])
def join_project(project_id):
    return jsonify({
        "projectId": project_id,
        "message": f"Joined {project_id}"
    })

@app.route("/leaveProject/<project_id>", methods=["GET"])
def leave_project(project_id):
    return jsonify({
        "projectId": project_id,
        "message": f"Left {project_id}"
    })

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
