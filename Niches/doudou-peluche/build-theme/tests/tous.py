"""Lance tous les fichiers de test du thème ; code de sortie non nul au premier échec."""
import subprocess, sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
codes = [subprocess.call([sys.executable, str(f)]) for f in sorted(ICI.glob("test_*.py"))]
sys.exit(1 if any(codes) else 0)
