import os

def analyze_project(path):
    files = os.listdir(path)
    if "requirements.txt" in files:
        return {"type": "python", "framework": "generic"}
    if "package.json" in files:
        return {"type": "node"}
    return {"type": "unknown"}