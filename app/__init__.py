"""
This is init file
"""
import os

from flask import Flask

#def create_app():
#    """Create and configure the Flask application."""

def create_app():
    """Create and configure the Flask application."""
    app = Flask(__name__)

    from app.routes import bp  # pylint: disable=import-outside-toplevel

    app.register_blueprint(bp)

    return app
    # base_dir = os.path.abspath(os.path.dirname(__file__))
    # app = Flask(
    #     __name__,

    #     template_folder=os.path.join(base_dir, "templates"),
    #     static_folder=os.path.join(base_dir, "static")
    #     #template_folder=os.path.join(base_dir, "..", "templates"),
    #     #static_folder=os.path.join(base_dir, "..", "static")
    # )

    # from .routes import bp
    # app.register_blueprint(bp)
    # return app
