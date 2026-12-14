from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

# Ensure the instance folder exists
try:
    os.makedirs(app.instance_path)
except OSError:
    pass

db = SQLAlchemy(app)

# Import routes after initializing app to avoid circular imports
from routes import *

if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Create database tables
        
        # Import and call the database initialization function directly
        import database as db_ops
        db_ops.initialize_database()
        
    app.run(debug=True)
