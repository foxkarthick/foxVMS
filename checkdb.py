from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from Website import create_app , db
from Website.models import Cominfo


app = create_app()
with app.app_context():
    records = Cominfo.query.all()
    if records:
        print(f"Found {len(records)} record(s) in the 'Cominfo' table.")
        for record in records:
            print(f"Company Name: {record.comp_name}, Address: {record.address1}")
    else:
        print("No records found in the 'Cominfo' table.")