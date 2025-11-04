from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime
from extensions import db
from models import Task

tasks_bp = Blueprint("tasks", __name__)

@tasks_bp.route("/tasks", methods=["GET"])
@jwt_required()
def get_tasks():
    current_user = get_jwt_identity()
    try:
        user_id = int(current_user)
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid user identity"}), 400

    completed = request.args.get('completed')
    priority = request.args.get('priority')
    category_id = request.args.get('category_id')

    query = Task.query.filter_by(user_id=user_id)
    if completed is not None:
        query = query.filter_by(completed=(completed.lower() == 'true'))

    if priority:
        query = query.filter_by(priority=priority)

    if category_id:
        query = query.filter_by(category_id=int(category_id))

    tasks = query.order_by(Task.created_at.desc()).all()
    return jsonify({
        "tasks": [task.to_dict() for task in tasks]
    }), 200

@tasks_bp.route("/tasks", methods=["POST"])
@jwt_required()
def create_task():
    current_user = get_jwt_identity()
    try:
        user_id = int(current_user)
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid user identity"}), 400

    data = request.get_json() or {}
    title = data.get("title")
    description = data.get("description")
    priority = data.get("priority", "medium")
    due_date_str = data.get("due_date")
    category_id = data.get("category_id")

    if not title:
        return jsonify({"error": "Title is required"}), 400

    due_date = None
    if due_date_str:
        try:
            due_date = datetime.fromisoformat(due_date_str)
        except ValueError:
            return jsonify({"error": "Invalid due_date format. Use ISO format"}), 400

    task = Task(
        title=title,
        description=description,
        priority=priority,
        due_date=due_date,
        user_id=user_id,
        category_id=category_id
    )

    db.session.add(task)
    db.session.commit()

    return jsonify({"message": "Task created successfully", "task": task.to_dict()}), 201

@tasks_bp.route("/tasks/<int:task_id>", methods=["PUT"])
@jwt_required()
def update_task(task_id):
    current_user = get_jwt_identity()
    try:
        user_id = int(current_user)
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid user identity"}), 400

    data = request.get_json() or {}

    task = Task.query.filter_by(id=task_id, user_id=user_id).first()

    if not task:
        return jsonify({"error": "Task not found"}), 404

    if "title" in data:
        task.title = data["title"]

    if "description" in data:
        task.description = data["description"]

    if "completed" in data:
        task.completed = data["completed"]

    if "priority" in data:
        task.priority = data["priority"]

    if "category_id" in data:
        task.category_id = data["category_id"]

    if "due_date" in data:
        if data["due_date"]:
            try:
                task.due_date = datetime.fromisoformat(data["due_date"])
            except ValueError:
                return jsonify({"error": "Invalid due_date format. Use ISO format"}), 400
        else:
            task.due_date = None

    db.session.commit()

    return jsonify({"message": "Task updated successfully", "task": task.to_dict()}), 200

@tasks_bp.route("/tasks/<int:task_id>", methods=["DELETE"])
@jwt_required()
def delete_task(task_id):
    current_user = get_jwt_identity()
    try:
        user_id = int(current_user)
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid user identity"}), 400

    task = Task.query.filter_by(id=task_id, user_id=user_id).first()

    if not task:
        return jsonify({"error": "Task not found"}), 404

    db.session.delete(task)
    db.session.commit()

    return jsonify({"message": "Task deleted successfully"}), 200
