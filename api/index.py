import sys
import os

# Add parent directory to path so we can import from Nobel Dashboard
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import the Dash app from the main file
from importlib.util import spec_from_file_location, module_from_spec

spec = spec_from_file_location("nobel_dashboard", os.path.join(os.path.dirname(os.path.dirname(__file__)), "Nobel Dashboard.py"))
nobel_module = module_from_spec(spec)
spec.loader.exec_module(nobel_module)

# Export the app for Vercel
app = nobel_module.app
