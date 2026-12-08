from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Demo-only in-memory storage. Tasks reset when the application restarts.
tasks = [
    {"id": 1, "title": "Learn Docker", "done": False},
    {"id": 2, "title": "Learn Jenkins CI/CD", "done": False},
    {"id": 3, "title": "Deploy on AWS EC2", "done": True},
]


@app.route("/")
def home():
    return render_template("index.html", tasks=tasks)


@app.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("title", "").strip()
    if title:
        next_id = max((task["id"] for task in tasks), default=0) + 1
        tasks.append({"id": next_id, "title": title, "done": False})
    return redirect(url_for("home"))


@app.route("/complete/<int:task_id>", methods=["POST"])
def complete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = not task["done"]
            break
    return redirect(url_for("home"))


@app.route("/health")
def health():
    return {"status": "healthy", "application": "Task Manager"}, 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
