import os
import uuid
from werkzeug.utils import secure_filename
from app.extensions import db
from app.models.attachment import FileAttachment

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp', 'pdf', 'docx', 'xlsx', 'txt', 'zip'}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB

class FileService:
    @staticmethod
    def allowed_file(filename):
        return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

    @staticmethod
    def save_attachment(file, uploader_id, upload_folder, message_id=None):
        if not file or not FileService.allowed_file(file.filename):
            return False, "Invalid file type or extension."

        filename = secure_filename(file.filename)
        ext = filename.rsplit('.', 1)[1].lower() if '.' in filename else ''
        unique_filename = f"{uuid.uuid4().hex}_{filename}"
        
        os.makedirs(upload_folder, exist_ok=True)
        file_path = os.path.join(upload_folder, unique_filename)
        file.save(file_path)

        file_size = os.path.getsize(file_path)
        if file_size > MAX_FILE_SIZE:
            os.remove(file_path)
            return False, "File size exceeds 10MB limit."

        file_type = 'image' if ext in {'png', 'jpg', 'jpeg', 'gif', 'webp'} else 'document'
        file_url = f"/static/uploads/{unique_filename}"

        attachment = FileAttachment(
            message_id=message_id,
            uploader_id=uploader_id,
            filename=unique_filename,
            original_name=filename,
            file_type=file_type,
            file_size=file_size,
            file_url=file_url
        )
        db.session.add(attachment)
        db.session.commit()
        return True, attachment
