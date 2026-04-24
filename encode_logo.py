import base64
import os

path = "/Users/tymofiikorobenko/.gemini/antigravity/brain/0b5bbaac-41ee-4c3d-9720-18443708c6eb/logo_new_1776988350802.png"
with open(path, "rb") as image_file:
    encoded_string = base64.b64encode(image_file.read()).decode('utf-8')
    print(encoded_string)
