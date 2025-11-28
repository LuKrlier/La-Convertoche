"""
Configuration pytest pour La Convertoche.
"""

import sys
from pathlib import Path

# Ajoute le répertoire parent au path pour importer main
sys.path.insert(0, str(Path(__file__).parent.parent))
