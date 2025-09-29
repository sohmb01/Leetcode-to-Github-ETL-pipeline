import requests
import base64
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent  # project root
CONFIG_PATH = BASE_DIR/ "config" / "config.json"

# Load config
with open(CONFIG_PATH, "r") as f:
    config = json.load(f)

GITHUB_TOKEN = config['githubToken']
REPO = config['githubRepo'] 
BRANCH = "main"


def pushToGithub(file, content, commitMessage):
    url = f"https://api.github.com/repos/{REPO}/contents/{file}"
    
    # Check if file exists to get SHA (needed to update)
    r = requests.get(url, headers={"Authorization": f"token {GITHUB_TOKEN}"})
    sha = r.json().get("sha")  # None if file doesn't exist
    
    # Prepare payload
    payload = {
        "message": commitMessage,
        "content": base64.b64encode(content.encode()).decode(),
        "branch": BRANCH
    }
    if sha:
        payload["sha"] = sha 
    
    # Push via GitHub API
    resp = requests.put(url, json=payload, headers={"Authorization": f"token {GITHUB_TOKEN}"})
    
    if resp.status_code in [200, 201]:
        print(f"✅ Successfully pushed {file}")
    else:
        print(f"❌ Failed to push {file}: {resp.json()}")