import os
import sys

# Make the app code in src/ importable from the step definitions.
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
