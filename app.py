# app.py
from flask import Flask, request, jsonify
from stress_check import stress_questionnaire, calculate_stress
from datetime import datetime, timedelta

app = Flask(__name__)

# -----------------------------
# In-memory storage
# -----------------------------
users = {
    "zoe": {
        "tasks": [],
        "pet": {"name": "Buddy", "energy": 50, "badges": [], "motivation": ""},
        "last_check": None
    }
}

# -----------------------------
# Home route
# -----------------------------
@app.route('/')
def home():
    return "StudyBuddy AI is running ✅"

# -----------------------------
# Add task
# -----------------------------
@app.route("/add_task", methods=["POST"])
def add_task():
    data = request.get_json()
    username = data.get("username", "zoe")
    task_name = data.get("task")
    deadline_str = data.get("deadline")  # e.g., "2025-10-08 18:00"
    if not task_name or not deadline_str:
        return jsonify({"error": "Task name and deadline required"}), 400

    task = {"name": task_name, "deadline": deadline_str, "completed": False}
    users[username]["tasks"].append(task)
    return jsonify({"message": f"Task '{task_name}' added!"})

# -----------------------------
# Generate schedule (without Google)
# -----------------------------
@app.route("/generate_schedule", methods=["GET"])
def generate_schedule():
    username = request.args.get("username", "zoe")
    user_tasks = users[username]["tasks"]

    schedule = []
    now = datetime.now()
    for task in user_tasks:
        task_time = datetime.strptime(task["deadline"], "%Y-%m-%d %H:%M")
        schedule.append({
            "task": task["name"],
            "start": (task_time - timedelta(hours=1)).strftime("%Y-%m-%d %H:%M"),
            "end": task_time.strftime("%Y-%m-%d %H:%M")
        })

    return jsonify({"schedule": schedule})

# -----------------------------
# Pet status
# -----------------------------
@app.route("/pet_status", methods=["GET"])
def pet_status():
    username = request.args.get("username", "zoe")
    return jsonify(users[username]["pet"])

# -----------------------------
# Complete task
# -----------------------------
@app.route("/complete_task", methods=["POST"])
def complete_task():
    data = request.get_json()
    username = data.get("username", "zoe")
    task_name = data.get("task")

    for task in users[username]["tasks"]:
        if task["name"] == task_name:
            task["completed"] = True
            users[username]["pet"]["energy"] += 10
            users[username]["pet"]["badges"].append(f"Completed {task_name}")
            if users[username]["pet"]["energy"] > 100:
                users[username]["pet"]["energy"] = 100
            return jsonify({"message": f"Task '{task_name}' completed!"})

    return jsonify({"error": "Task not found"}), 404

# -----------------------------
# Reminders
# -----------------------------
@app.route("/reminders", methods=["GET"])
def reminders():
    username = request.args.get("username", "zoe")
    reminders_list = []
    now = datetime.now()
    for task in users[username]["tasks"]:
        if not task["completed"]:
            deadline = datetime.strptime(task["deadline"], "%Y-%m-%d %H:%M")
            delta = (deadline - now).total_seconds() / 60
            if delta <= 60:
                reminders_list.append(f"Task '{task['name']}' is due soon!")
    return jsonify({"reminders": reminders_list})

# -----------------------------
# Stress check
# -----------------------------
@app.route('/stress_check', methods=['GET'])
def get_stress_questions():
    return jsonify(stress_questionnaire())

@app.route('/stress_check', methods=['POST'])
def submit_stress_answers():
    try:
        data = request.get_json() or {}
        answers = data.get("answers")
        username = data.get("username", "zoe")

        # validate
        if not isinstance(answers, list) or len(answers) == 0:
            return jsonify({"error": "Provide 'answers' as a non-empty list of numbers"}), 400
        if not all(isinstance(a, (int, float)) for a in answers):
            return jsonify({"error": "All answers must be numbers"}), 400

        result = calculate_stress(answers)

        # update pet energy based on stress
        score = result.get("score", 0)
        pet = users.setdefault(username, {}).setdefault("pet", {"name":"Buddy","energy":50,"badges":[], "motivation":""})

        if score > 3.5:
            pet["energy"] = max(0, pet.get("energy",50) - 5)
            pet["motivation"] = "Take a short break! Your buddy is cheering for you!"
        else:
            pet["energy"] = min(100, pet.get("energy",50) + 5)
            pet["motivation"] = "You're doing great! Keep going!"

        pet["last_stress_score"] = score

        return jsonify(result)
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({"error": "internal server error", "details": str(e)}), 500

# -----------------------------
# Run the app
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True, port=5000)
