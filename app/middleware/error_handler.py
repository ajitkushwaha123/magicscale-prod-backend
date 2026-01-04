from flask import jsonify
from app.utils.exceptions import AppException

def register_error_handlers(app) :
    @app.errorhandler(AppException)
    def handle_app_exception(error):
        return jsonify({
            "success" : False,
            "error" : {
                "message" : error.message,
                "code" : error.error_code
            }
        }),error.status_code or 404
        
    @app.errorhandler(404)
    def handle_404(error):
        return jsonify({
            "success" : False,
            "error" : {
                "message" : error.message or "Resource not found",
                "code" : error.error_code or "NOT_FOUND"
            }
        }),error.status_code 
        
    @app.errorhandler(Exception)
    def handle_exception(error):
        print(error)
        return jsonify({
            "success" : False,
            "error" : {
                "message" : error.message or "Internal server error",
                "code" : error.error_code or "INTERNAL_ERROR"
            }
        }),error.status_code or 500
         