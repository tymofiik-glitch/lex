import base64
import os
# Relative path from /Users/tymofiikorobenko/Desktop/LexNavigator
path = "../../.gemini/antigravity/brain/0b5bbaac-41ee-4c3d-9720-18443708c6eb/media__1777029009088.png"
if os.path.exists(path):
    with open(path, "rb") as f:
        print(base64.b64encode(f.read()).decode())
else:
    print(f"Error: {path} not found")
