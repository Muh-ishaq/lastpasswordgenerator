"""
This is init file
"""

from flask import Flask 
"""Os imported"""
import os

def create_app():
    base_dir = os.path.abspath(os.path.dirname(__file__))
    app = Flask(
        __name__,

        template_folder=os.path.join(base_dir, "templates"),
        static_folder=os.path.join(base_dir, "static")
        #template_folder=os.path.join(base_dir, "..", "templates"),
        #static_folder=os.path.join(base_dir, "..", "static")
    )

    from .routes import bp
    app.register_blueprint(bp)
    return app
