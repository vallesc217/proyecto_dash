import sys
import os
from pathlib import Path

# Add parent directory to path
parent_dir = str(Path(__file__).parent.parent)
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

print(f"Parent directory: {parent_dir}", flush=True)
print(f"Files in parent: {os.listdir(parent_dir)}", flush=True)

try:
    # Import the Dash app
    import importlib.util
    dashboard_path = os.path.join(parent_dir, "Nobel Dashboard.py")
    print(f"Loading dashboard from: {dashboard_path}", flush=True)

    spec = importlib.util.spec_from_file_location(
        "nobel_dashboard",
        dashboard_path
    )
    nobel_module = importlib.util.module_from_spec(spec)
    sys.modules["nobel_dashboard"] = nobel_module
    spec.loader.exec_module(nobel_module)
    app = nobel_module.app

    print("Dash app loaded successfully", flush=True)

except Exception as e:
    print(f"Error loading Dash app: {e}", flush=True)
    import traceback
    traceback.print_exc()
    raise

# Vercel serverless function
def handler(event, context):
    """Vercel serverless function handler"""
    try:
        print(f"Request method: {event.get('httpMethod')}", flush=True)
        print(f"Request path: {event.get('path')}", flush=True)

        # For Vercel, we need to handle the request differently
        # Dash apps need to be served through a proper WSGI/ASGI server
        # This is a simplified approach - in production you'd use gunicorn or similar

        # For now, let's return a simple response to test if the function is working
        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'text/html',
            },
            'body': '<h1>Nobel Dashboard is loading...</h1><p>If you see this, the serverless function is working!</p>'
        }

    except Exception as e:
        print(f"Handler error: {e}", flush=True)
        import traceback
        traceback.print_exc()
        return {
            'statusCode': 500,
            'body': f'Error: {str(e)}'
        }
