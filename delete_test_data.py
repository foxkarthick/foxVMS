from Website import create_app, db
from Website.models import Visitor, Checkin, User,Cominfo,FormSettings
from werkzeug.security import generate_password_hash, check_password_hash

app = create_app()

with app.app_context():
    # Delete all records
    db.session.query(Checkin).delete()
    db.session.query(Visitor).delete()
    db.session.query(User).delete()
    db.session.query(Cominfo).delete()
    db.session.query(FormSettings).delete()
    db.session.commit()
    print("Test data deleted successfully!")

# Create a new user
    new_user = User(
                    #email=t_email,
                    username='admin',
                    first_name='Admin',
                    password=generate_password_hash('admin123', method="scrypt"),
                    status='Active',
                    role='Admin'
                )
    db.session.add(new_user)
    try:
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        print(f"Error creating user: {e}")
    else:
        # User created successfully
        print("Admin User created successfully!")
    finally:
        db.session.close()
    