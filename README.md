# LC to GitHub ETL Migration

This project automates the extraction of solved problems from **LeetCode** using their internal GraphQL APIs, retrieves the best accepted submissions, and pushes the solution code to a **GitHub repository**. It follows a simple **ETL (Extract → Transform → Load)** pipeline.

---

## 📂 Project Structure

```
LC_to_Github_ETL_Migration/
├── config/
│   ├── config.example.json   # Sample config (copy and rename to config.json)
│   ├── config.json           # Actual config (not committed)
├── data/
│   ├── solved_problems.csv   # Stores fetched problem data
│   ├── solved_problems_dummy.csv
├── etl/
│   ├── fetchAllProblems.py   # Extract step: fetch all problems
│   ├── saveSolutions.py      # Transform and Load step: save solutions and push to GitHub
├── scripts/
│   ├── queries.py            # GraphQL queries
├── utils/
│   ├── pushToGithub.py       # Handles GitHub API integration
│   ├── runGraphQL.py         # Runs GraphQL queries
│   ├── config_loader.py      # Loads configs from config.json
├── main.py                   # Entry point to run full ETL pipeline
├── requirements.txt          # Python dependencies
├── README.md
└── .gitignore
```

---

## ⚙️ Setup

### 1. Clone the Repository

```bash
git clone https://github.com/sohmb01/Leetcode-to-Github-ETL-pipeline.git
cd LC_to_Github_ETL_Migration
```

### 2. Create a Virtual Environment (optional but recommended)

```bash
python3 -m venv venv
source venv/bin/activate   # macOS/Linux
venv\Scripts\activate      # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Settings

* Copy `config/config.example.json` → `config/config.json`
* Update it with your credentials:

```json
{   
    "leetcode_session": "your_leetcode_session_cookie",
    "csrf_token": "your_leetcode_csrf_token",
    "githubToken": "your_github_personal_access_token",
    "githubRepo": "username/repo-name",
    "username":"your_leetcode_username"
}

```

---

## ▶️ Run the Project

### Run full ETL pipeline

# Step 1: Load Solved Problems into csv file
```bash
python -m etl.fetchAllProblems
```
# Step 2: Find Best Solutions for each problem and push it to remote repo
```bash
python -m etl.saveSolutions
```

This will:

1. Fetch all problems from LeetCode
2. Filter for solved ones
3. Get best submission code
4. Save locally and push to GitHub

---

## 🛠️ Development

### Run individual ETL steps

```bash
python etl/fetchAllProblems.py   # Extract
python etl/saveSolutions.py      # Transform and Load 
```
---

## 📦 Requirements

Dependencies are listed in `requirements.txt`:

```
requests
pandas
```

Install with:

```bash
pip install -r requirements.txt
```

---

## 🚀 Future Improvements

* Add retry logic for GraphQL queries
* Store logs with timestamps in `/logs`
* Add Docker support for running anywhere
* Better error handling for GitHub push failures
