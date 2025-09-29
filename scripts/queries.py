ALL_PROBLEMS_QUERY = """
query allProblems {  problemsetQuestionListV2( categorySlug: ""    limit: 9999  ){    
    questions {      
        titleSlug      
        status 
        }  
    }
}
"""

PROBLEM_SUBMISSIONS_QUERY = """
query getSubmissions($slug: String!, $lastKey: String) {
  submissionList(
    limit: 20
    offset: 0
    lastKey: $lastKey
    questionSlug: $slug
  ) {
    submissions {
      id
      statusDisplay
      lang 
      runtime
      url
    }
    hasNext
    lastKey
  }
}
"""

SUBMISSION_DETAILS_QUERY = """
query submissionDetails($id: Int!) {
  submissionDetails(submissionId: $id) {
    code
    runtimeDisplay
    lang {
      name
      id
    }
    runtime
    timestamp
  }
}
"""

