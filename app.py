from flask import Flask, jsonify
from app.utils.responses import success_response
from app.routes.auth_routes import auth_bp
from app.config import Config
from app.extensions.jwt import jwt
from app.extensions.limiter import limiter
from app.middleware.error_handler import register_error_handlers
from db import get_all_collections_with_count
from app.routes.pricing_routes import pricing_bp

def create_app(): 
    app = Flask(__name__)
    app.config.from_object(Config)
    jwt.init_app(app)
    limiter.init_app(app)
    register_error_handlers(app)
    
    app.register_blueprint(auth_bp , url_prefix="/api/auth")
    app.register_blueprint(pricing_bp , url_prefix="/api/pricing")
    
    
    return app

app = create_app()

@app.route("/" , methods=["GET"])
def welcome():
    return success_response("This is Welcome Route" , None , 200)

@app.route("/db" , methods=["GET"])
def db_health():
    return get_all_collections_with_count()
    # return success_response("DB Details Fetched Successfully" , data , 200)
    
if __name__ == "__main__":
    app.run(debug=True)