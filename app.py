from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "✅ Flask HW5 backend is running successfully!"


@app.route("/checkin", methods=["GET"])
def check_in():
    project_id = request.args.get("projectId")
    qty = request.args.get("qty", type=int)
    return jsonify({"message": f"{qty} hardware checked in", "projectId": project_id})

@app.route("/checkout", methods=["GET"])
def check_out():
    project_id = request.args.get("projectId")
    qty = request.args.get("qty", type=int)
    return jsonify({"message": f"{qty} hardware checked out", "projectId": project_id})

@app.route("/joinProject/<project_id>", methods=["GET"])
def join_project(project_id):
    return jsonify({"message": f"Joined {project_id}", "projectId": project_id})

@app.route("/leaveProject/<project_id>", methods=["GET"])
def leave_project(project_id):
    return jsonify({"message": f"Left {project_id}", "projectId": project_id})

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
