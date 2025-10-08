import json
from datetime import datetime, timedelta

def load_tasks(file_path):
    with open(file_path, "r") as f:
        data = json.load(f)
    return data["tasks"], data["study_hours_per_day"], data["start_time"]

def generate_schedule(tasks, study_hours_per_day, start_time):
    today = datetime.now().date()
    start_time = datetime.strptime(start_time, "%H:%M").time()
    schedule = {}

    # Sort tasks by deadline
    tasks.sort(key=lambda x: x["deadline"])

    current_day = today
    for task in tasks:
        deadline = datetime.strptime(task["deadline"], "%Y-%m-%d").date()
        days_left = (deadline - current_day).days
        if days_left <= 0:
            days_left = 1

        hours_per_task = round(study_hours_per_day / len(tasks), 2)
        plan = []
        start = datetime.combine(current_day, start_time)

        for i in range(int(hours_per_task)):
            plan.append(f"{start.strftime('%H:%M')} - {task['subject']} ({task['task']})")
            start += timedelta(hours=1)
            if i % 2 == 1:
                plan.append(f"{start.strftime('%H:%M')} - Hydration/Stretch Break 🧃")

        schedule[str(current_day)] = plan
        current_day += timedelta(days=1)

    return schedule

def save_schedule(schedule):
    with open("data/schedule_output.json", "w") as f:
        json.dump(schedule, f, indent=4)
    print("✅ Schedule saved to data/schedule_output.json")

if __name__ == "__main__":
    tasks, hours, start = load_tasks("data/user_tasks.json")
    schedule = generate_schedule(tasks, hours, start)
    save_schedule(schedule)
