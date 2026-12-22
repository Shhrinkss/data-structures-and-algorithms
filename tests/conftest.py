import os
import sys

# Make the repo root importable so tests can do `from src.linked_list import ...`
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
