from chess_gemini.tools import get_opponent_move
import json

result = get_opponent_move()
print(json.dumps(result, indent=2))
