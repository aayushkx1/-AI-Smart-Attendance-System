"""
Application entry point.

Run this file to start the Flask development server.
"""

from app import create_app

# Create the Flask application.
app = create_app()


if __name__ == "__main__":
    # Start the development server.
    app.run(debug=True)