import sys
import os

# Add the AIDLINK package directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'AIDLINK'))

from dynamic_app import app

# Vercel expects the Flask app to be named 'app'
handler = app
