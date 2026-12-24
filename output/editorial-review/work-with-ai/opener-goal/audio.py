from pathlib import Path
import sys
X=Path(__file__).resolve().parent
sys.path.insert(0,str(X.parent/'simple'))
from render import *
import soundfile as sf
previous=X.parent/'opener'
approved=previous/'goal-check-preview.wav'
