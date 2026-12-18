import sys
from pathlib import Path

# Include the project root when this file is executed directly.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app import create_app
app = create_app()
if __name__ == '__main__': app.run(debug=True, port=5000)
