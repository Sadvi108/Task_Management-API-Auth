from flask import Flask, jsonify, request
from config import Config
from extensions import db, bcrypt, jwt, migrate
from routes.auth import auth_bp
from routes.tasks import tasks_bp
from routes.categories import categories_bp
from logger import setup_logger

def create_app(config_object=Config):
    app = Flask(__name__)
    app.config.from_object(config_object)

    # Initialize logger
    logger = setup_logger()

    # Initialize extensions
    db.init_app(app)
    bcrypt.init_app(app)
    jwt.init_app(app)
    migrate.init_app(app, db)

    # Create database tables
    with app.app_context():
        db.create_all()

    # Register blueprints
    app.register_blueprint(auth_bp, url_prefix="/api")
    app.register_blueprint(tasks_bp, url_prefix="/api")
    app.register_blueprint(categories_bp, url_prefix="/api")

    # Simple health and root
    @app.route("/api/health", methods=["GET"])
    def health():
        return jsonify({"status": "healthy"}), 200

    @app.route("/", methods=["GET"])
    def home():
        return jsonify({
            "message": "Task Manager API",
            "version": "1.0",
            "endpoints": {
                "auth": ["/api/register", "/api/login", "/api/refresh"],
                "tasks": ["/api/tasks"],
                "categories": ["/api/categories"]
            }
        }), 200

    @app.route("/api/welcome", methods=["GET"])
    def welcome():
        logger.info(f"Request received: {request.method} {request.path}")
        return jsonify({"message": "Welcome to the Task Manager API!"}), 200

    # Generic error handlers (friendly JSON)
    @app.errorhandler(400)
    def bad_request(e):
        return jsonify({"error": "Bad request", "message": getattr(e, "description", "")}), 400

    @app.errorhandler(401)
    def unauthorized(e):
        return jsonify({"error": "Unauthorized", "message": getattr(e, "description", "")}), 401

    @app.errorhandler(404)
    def not_found(e):
        return jsonify({"error": "Not found"}), 404

    @app.errorhandler(500)
    def server_error(e):
        return jsonify({"error": "Server error"}), 500

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
