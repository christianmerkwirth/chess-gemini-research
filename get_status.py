from chess_gemini.tools import get_board_status
import json

status = get_board_status()
print(json.dumps(status, indent=2))
