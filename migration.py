from flask_migrate import Migrate
from Website import create_app as create_website_app, db
from Website.models import Visitor, Checkin, User, Role

migrate = Migrate()

def create_app():
    app = create_website_app()
    migrate.init_app(app, db)
    return app