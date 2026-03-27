import sys
from chess_gemini.tools import play_move
import json

if len(sys.argv) > 1:
    result = play_move(sys.argv[1])
    print(json.dumps(result, indent=2))
else:
    print(json.dumps({"error": "No move provided."}, indent=2))
