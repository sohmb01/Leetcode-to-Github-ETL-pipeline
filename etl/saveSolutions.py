import csv
import requests
import base64
import json
import pandas as pd
import os
from pathlib import Path
from scripts.queries import SUBMISSION_DETAILS_QUERY
from utils.runGraphQL import run_graphql
from utils.pushToGithub import pushToGithub

BASE_DIR = Path(__file__).resolve().parent.parent  # project root
CONFIG_PATH = BASE_DIR/ "config" / "config.json"
DATA_DIR = "data"
FILENAME = os.path.join(DATA_DIR, "solved_problems.csv")
# FILENAME = os.path.join(DATA_DIR, "solved_problems_dummy.csv")

CODE_DIR = BASE_DIR / "data" / "solutions"

# Load config
with open(CONFIG_PATH, "r") as f:
    config = json.load(f)

# Map languages to file extensions
LANG_EXT_MAP = {
    "python3": "py",
    "python": "py",
    "javascript": "js",
    "java": "java",
    "mysql": "sql",
    "cpp": "cpp",
}

# Map languages to comment header
COMMENT_CHAR_MAP = {
        "python3": "#",
        "python": "#",
        "javascript": "//",
        "java": "//",
        "mysql": "--",
        "cpp": "//"
}

def save_code(title_slug, code, language, problemId, problemTitle, difficulty, runtime = None):
    ext = LANG_EXT_MAP.get(language.lower(), "txt")
    filepath = f"solutions/{difficulty}/{problemId}.{title_slug}.{ext}"
    comment_char = COMMENT_CHAR_MAP.get(language.lower(), "#")

    header_lines = [
        f"{comment_char} Problem ID: {problemId}",
        f"{comment_char} Title: {problemTitle}"
    ]
    if runtime:
        header_lines.append(f"{comment_char} Runtime: {runtime}")

    header = "\n".join(header_lines) + "\n\n"
    content = header + code
    pushToGithub(filepath, content, f"Add solution {title_slug}")
    

def getSubmissionDetails(id):
    SUBMISSIONS_DETAILS_VARIABLES = json.dumps({"id": id})
    response = run_graphql(query = SUBMISSION_DETAILS_QUERY, variables= SUBMISSIONS_DETAILS_VARIABLES)
    return response["data"]["submissionDetails"]


if __name__ == "__main__":

    df = pd.read_csv(FILENAME)
    for _,row in df.iterrows():
        submissionDetails = getSubmissionDetails(row["submissionId"])
        save_code(row["titleSlug"],submissionDetails["code"],submissionDetails["lang"]["name"],row["id"],row["title"],row["difficulty"],submissionDetails["runtimeDisplay"] )


