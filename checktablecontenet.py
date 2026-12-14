from migration import create_app
from Website.models import db, Cominfo

app = create_app()

with app.app_context():
    # Fetch all records from the Cominfo table
    records = Cominfo.query.all()
    if records:
        print(f"Found {len(records)} record(s) in the 'Cominfo' table.")
        for record in records:
            print(f"Company Name: {record.comp_name}, Address: {record.address1}")
    else:
        print("No records found in the 'Cominfo' table.")