import sys
import os

sys.path.append('C:\Python\MaingaurdVMS')

from flask_app import app as application
application.secret_key = 'anythingwished'

from Website import create_app as app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True)
