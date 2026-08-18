import os
from flask import Blueprint, request, jsonify, current_app
from flask_login import current_user, login_required
from app.services.file_service import FileService

files_bp = Blueprint("files", __name__, url_prefix="/api/files")

@files_bp.route("/upload", methods=["POST"])
@login_required
def upload_file():
    if "file" not in request.files:
        return jsonify({"error": "No file part in request"}), 400

    file = request.files["file"]
    if file.filename == "":
        return jsonify({"error": "No file selected"}), 400

    upload_folder = os.path.join(current_app.static_folder, "uploads")
    success, result = FileService.save_attachment(file, current_user.id, upload_folder)

    if success:
        return jsonify(result.to_dict()), 201
    return jsonify({"error": result}), 400
