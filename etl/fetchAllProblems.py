# Fetch all problems and filter them to save the title-slugs of the solved problems
from scripts.queries import ALL_PROBLEMS_QUERY, PROBLEM_SUBMISSIONS_QUERY
from utils.runGraphQL import run_graphql
import csv
import os
import json
from pathlib import Path

DATA_DIR = "data"
FILENAME = os.path.join(DATA_DIR, "solved_problems.csv")
BASE_DIR = Path(__file__).resolve().parent.parent  # project root
CONFIG_PATH = BASE_DIR/ "config" / "config.json"

# Load config
with open(CONFIG_PATH, "r") as f:
    config = json.load(f)

USERNAME = config['username']

def create_csv(filename, headers):
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    print("creating csv file ...")
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(headers)

def add_row(filename, row):
    with open(filename, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(row)

def getBestSubmission(titleSlug):
    PROBLEM_SUBMISSIONS_VARIABLES = json.dumps({"slug":titleSlug, "lastKey": None})
    response = run_graphql(query = PROBLEM_SUBMISSIONS_QUERY, variables= PROBLEM_SUBMISSIONS_VARIABLES)
    submissions = response["data"]["submissionList"]["submissions"]
    bestSubmission = None
    for submission in submissions:
        if submission["statusDisplay"] == "Accepted":
            if not bestSubmission:
                bestSubmission = submission
            else:
                if (bestSubmission["lang"] != "python3" and submission["lang"] == "python3") or (bestSubmission["lang"] == submission["lang"] and submission["runtime"] < bestSubmission["runtime"] ):
                    bestSubmission = submission
    return bestSubmission

def fetchAllProblems():
    try:
        ALL_PROBLEMS_VARIABLES = json.dumps({"username":USERNAME})
        response = run_graphql(query = ALL_PROBLEMS_QUERY, variables= ALL_PROBLEMS_VARIABLES)
        questions = response["data"]["problemsetQuestionListV2"]["questions"]
        create_csv(FILENAME,["id","title","titleSlug","difficulty","submissionId","lang"])
        for question in questions:
            if question["status"] == "SOLVED":
                bestSubmission = getBestSubmission(question["titleSlug"])
                row = [question["id"],question["title"],question["titleSlug"], question["difficulty"], bestSubmission["id"], bestSubmission["lang"] ]
                add_row(FILENAME, row)
        print(f"✅ Saved solved problems to {FILENAME}")

    except Exception as e: 
        print("Failed to fetch all the problems for the given user:", e)

if __name__ == "__main__":
    fetchAllProblems()