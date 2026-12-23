from flask import Flask, render_template, url_for, request, redirect, jsonify
from database import get_projects, add_project, get_project, update_project, delete_project
from database import get_checklist_items, add_checklist_item, calculate_project_progress, update_checklist_item, edit_checklist_item, delete_checklist_item
from datetime import date

app = Flask(
    __name__,
    static_folder="public/static",
    static_url_path="/static"
    )

@app.route("/")
def dashboard():
    projects = get_projects()

    total_projects = len(projects)
    in_progress = 0
    completed = 0
    due_soon = 0

    for project in projects:
        if project["status"] == "In Progress":
            in_progress += 1

        elif project["status"] == "Completed":
            completed += 1

    today = date.today()

    current_projects = []

    for project in projects:
        deadline = project["deadline"]

        if deadline:
            deadline_date_raw = date.fromisoformat(deadline)
            days_remaining = (deadline_date_raw - today).days
            deadline_date = deadline_date_raw.strftime("%B %d, %Y")

            if project["status"] != "Completed" and 0 <= days_remaining <= 7:
                due_soon += 1

            if days_remaining < 0:
                urgency = "overdue"
            elif days_remaining <= 3:
                urgency = "urgent"
            elif days_remaining <= 7:
                urgency = "approaching"
            else:
                urgency = "safe"
        else:
            continue

        current_projects.append({
            "project": project,
            "days_remaining": days_remaining,
            "urgency": urgency,
            "deadline_date": deadline_date
        })



    current_projects.sort(
        key=lambda x: x["days_remaining"] 
        if x["days_remaining"] is not None else float("inf")
    )

    current_projects = current_projects[:5]

    return render_template(
        "dashboard.html", 
        current_projects=current_projects,
        total_projects=total_projects,
        in_progress=in_progress,
        completed=completed,
        due_soon=due_soon
    )

@app.route("/projects")
def projects():
    projects = get_projects()
    return render_template("projects.html", projects=projects)

@app.route("/projects/add", methods=["GET", "POST"])
def add_project_page():
    if request.method == "POST":
        name = request.form["name"]
        description = request.form["description"]
        status = request.form["status"]
        priority = request.form["priority"]
        deadline = request.form["deadline"]

        project_data = add_project(name, description, status, priority, deadline)

        project_id = project_data[0]["id"]

        checklist_items = request.form.getlist("checklist-items")

        for item in checklist_items:
            item = item.strip()

            if item:
                add_checklist_item(project_id, item)

        return redirect(url_for("projects"))

    return render_template("add_project.html")

@app.route("/projects/edit/<int:project_id>", methods=["GET", "POST"])
def edit_project_page(project_id):
    project = get_project(project_id)

    if request.method == "POST":
        name = request.form["name"]
        description = request.form["description"]
        status = request.form["status"]
        priority = request.form["priority"]
        deadline = request.form["deadline"]

        update_project(
            project_id,
            name,
            description,
            status,
            priority,
            deadline
        )

        return redirect(url_for("projects"))

    return render_template("edit_project.html", project=project)
    
@app.route("/projects/delete/<int:project_id>", methods=["POST"])
def delete_project_page(project_id):
    delete_project(project_id)

    return redirect(url_for("projects"))

@app.route("/projects/<int:project_id>")
def project_details(project_id):
    project = get_project(project_id)

    checklist_items = get_checklist_items(project_id)

    progress = calculate_project_progress(project_id)

    return render_template(
        "project_details.html",
        project=project,
        checklist_items=checklist_items,
        progress=progress
    )

@app.route("/checklist/<int:item_id>", methods=["POST"])
def update_checklist(item_id):
    data = request.get_json()

    is_completed = data.get("is_completed")

    if not isinstance(is_completed, bool):
        return jsonify({"error":  "Invalid completion value"}), 400

    update_checklist_item(item_id, is_completed)

    return jsonify({"success": True})

@app.route("/projects/<int:project_id>/checklist", methods=["POST"])
def add_checklist(project_id):
    data = request.get_json(silent=True) or {}

    task_name = data.get("task_name")

    if not isinstance(task_name, str) or not task_name.strip():
        return jsonify({"error": "Task name is required"}), 400

    task_name = task_name.strip()

    add_checklist_item(project_id, task_name)

    return jsonify({"success": True})

@app.route("/checklist/<int:item_id>/edit", methods=["POST"])
def edit_checklist(item_id):
    data = request.get_json(silent=True) or {}

    task_name = data.get("task_name")

    if not isinstance(task_name, str) or not task_name.strip():
        return jsonify({"error": "Task name is required"}), 400

    edit_checklist_item(item_id, task_name.strip())

    return jsonify({"success": True})

@app.route("/checklist/<int:item_id>/delete", methods=["DELETE"])
def delete_checklist(item_id):

    delete_checklist_item(item_id)

    return jsonify({"success": True})


if __name__ == "__main__":
    app.run(debug=True)