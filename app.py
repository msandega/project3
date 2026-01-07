from flask import Flask
from app.routes import payment_routes

def create_app():
    app = Flask(__name__)
    app.register_blueprint(payment_routes)
    return app

app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
