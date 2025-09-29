import requests
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent  # project root
CONFIG_PATH = BASE_DIR/ "config" / "config.json"

# Load config
with open(CONFIG_PATH, "r") as f:
    config = json.load(f)

LEETCODE_URL = "https://leetcode.com/graphql/"
HEADERS = {
    "Content-Type": "application/json",
    "Cookie": f"LEETCODE_SESSION={config['leetcode_session']}; csrftoken={config['csrf_token']}",
    "x-csrftoken": config['csrf_token'],
    "Referer": "https://leetcode.com",
    "User-Agent": "Mozilla/5.0",
}

def run_graphql(query: str, variables: dict = None):
    payload = {
        "query": query,
        "variables": variables or {}
    }
    response = requests.post(LEETCODE_URL, json=payload, headers=HEADERS)
    response.raise_for_status()
    return response.json()


# --- Example usage ---
query = """
query allProblems {
  problemsetQuestionListV2(categorySlug:"", limit: 10) {
    questions {
      titleSlug
      status
    }
  }
}
"""

data = run_graphql(query)
print(data)
