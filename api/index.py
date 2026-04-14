import sys
import os
from pathlib import Path

# Add parent directory to path
parent_dir = str(Path(__file__).parent.parent)
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

try:
    # Try direct import first
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "nobel_dashboard",
        os.path.join(parent_dir, "Nobel Dashboard.py")
    )
    nobel_module = importlib.util.module_from_spec(spec)
    sys.modules["nobel_dashboard"] = nobel_module
    spec.loader.exec_module(nobel_module)
    app = nobel_module.app
except Exception as e:
    print(f"Error loading Dash app: {e}", flush=True)
    raise

# WSGI handler for Vercel
def handler(request):
    """WSGI application handler for Vercel"""
    return app(request.environ, request.start_response)
