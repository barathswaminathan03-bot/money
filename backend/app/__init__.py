from flask import Flask, jsonify
try:
    from flask_cors import CORS
except ImportError:
    # Allows offline educational runs; Flask-Cors remains the declared dependency.
    def CORS(app, resources=None):
        @app.after_request
        def add_cors(response):
            response.headers['Access-Control-Allow-Origin'] = 'http://localhost:5173'
            response.headers['Access-Control-Allow-Headers'] = 'Content-Type'
            response.headers['Access-Control-Allow-Methods'] = 'GET, POST, PATCH, OPTIONS'
            return response
        return app
from config import MAX_CONTENT_LENGTH

def create_app():
    app = Flask(__name__)
    app.config['MAX_CONTENT_LENGTH'] = MAX_CONTENT_LENGTH
    CORS(app, resources={r'/api/*': {'origins': 'http://localhost:5173'}})
    from .routes.api import api
    app.register_blueprint(api, url_prefix='/api')
    @app.errorhandler(413)
    def too_large(_): return jsonify(error='Upload exceeds the 10 MB limit.'), 413
    @app.errorhandler(404)
    def not_found(_): return jsonify(error='Endpoint not found.'), 404
    return app
