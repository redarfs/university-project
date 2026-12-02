from flask import Flask
from config import Config
from extensions import db, login_manager
from routes.public import public_bp
from routes.admin import admin_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)
    login_manager.init_app(app)
    app.register_blueprint(public_bp)
    app.register_blueprint(admin_bp)

    with app.app_context():
        db.create_all()
        from models import User
        import os
        if not User.query.filter_by(username=os.getenv("ADMIN_USERNAME", "admin")).first():
            admin = User(username=os.getenv("ADMIN_USERNAME", "admin"))
            admin.set_password(os.getenv("ADMIN_PASSWORD", "admin123"))
            db.session.add(admin)
            db.session.commit()
    return app

app = create_app()

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(host='0.0.0.0', port=5000)
