from flask import render_template, jsonify, request

def register_error_handlers(app):
    def wants_json_response():
        return (
            request.path.startswith('/api/') or 
            request.accept_mimetypes.best == 'application/json'
        )

    @app.errorhandler(400)
    def bad_request_error(error):
        msg = getattr(error, 'description', 'Bad Request')
        if wants_json_response():
            return jsonify({'error': msg, 'status': 400}), 400
        return render_template('error.html', error_code="400", error_title="Bad Request", error_message=msg), 400

    @app.errorhandler(401)
    def unauthorized_error(error):
        if wants_json_response():
            return jsonify({'error': 'Unauthorized', 'status': 401}), 401
        return render_template('error.html', error_code="401", error_title="Unauthorized", error_message="You must be logged in to access this page."), 401

    @app.errorhandler(403)
    def forbidden_error(error):
        if wants_json_response():
            return jsonify({'error': 'Forbidden', 'status': 403}), 403
        return render_template('error.html', error_code="403", error_title="Access Denied", error_message="You do not have permission to access this resource."), 403

    @app.errorhandler(404)
    def not_found_error(error):
        if wants_json_response():
            return jsonify({'error': 'Resource not found', 'status': 404}), 404
        return render_template('error.html', error_code="404", error_title="Page Not Found", error_message="The requested page or resource could not be found."), 404

    @app.errorhandler(500)
    def internal_error(error):
        if wants_json_response():
            return jsonify({'error': 'Internal server error', 'status': 500}), 500
        return render_template('error.html', error_code="500", error_title="Server Error", error_message="An internal server error occurred. Please try again later."), 500
