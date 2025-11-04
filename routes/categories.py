from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from extensions import db
from models import Category

categories_bp = Blueprint("categories", __name__)

@categories_bp.route("/categories", methods=["GET"])
@jwt_required()
def get_categories():
    current_user = get_jwt_identity()
    try:
        user_id = int(current_user)
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid user identity"}), 400

    categories = Category.query.filter_by(user_id=user_id).order_by(Category.created_at.desc()).all()
    return jsonify({"categories": [c.to_dict() for c in categories]}), 200

@categories_bp.route("/categories", methods=["POST"])
@jwt_required()
def create_category():
    current_user = get_jwt_identity()
    try:
        user_id = int(current_user)
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid user identity"}), 400

    data = request.get_json() or {}
    name = data.get("name")
    color = data.get("color", "#3498db")

    if not name:
        return jsonify({"error": "Category name is required"}), 400

    category = Category(name=name, color=color, user_id=user_id)
    db.session.add(category)
    db.session.commit()
    return jsonify({"message": "Category created successfully", "category": category.to_dict()}), 201

@categories_bp.route("/categories/<int:category_id>", methods=["DELETE"])
@jwt_required()
def delete_category(category_id):
    current_user = get_jwt_identity()
    try:
        user_id = int(current_user)
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid user identity"}), 400

    category = Category.query.filter_by(id=category_id, user_id=user_id).first()
    if not category:
        return jsonify({"error": "Category not found"}), 404

    db.session.delete(category)
    db.session.commit()
    return jsonify({"message": "Category deleted successfully"}), 200
