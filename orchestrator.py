from agents.job_analyzer import analyze_job
from agents.profile_analyzer import analyze_profile
from agents.job_matcher import match_job_and_profile
from agents.profile_improver import improve_profile
from agents.interview_coach import prepare_interview

JOB_KEYS = ["job_title", "required_technical_skills", "soft_skills",
            "qualifications", "experience_required", "responsibilities"]
PROFILE_KEYS = ["technical_skills", "soft_skills", "projects", "experience",
                "education", "strengths", "missing_or_unclear_info"]
MATCH_KEYS = ["match_score", "matching_skills", "partial_matches",
              "missing_skills", "summary"]
IMPROVE_KEYS = ["headline_suggestions", "about_section", "skills_to_highlight",
                "project_improvements", "add_only_if_true"]
INTERVIEW_KEYS = ["technical_questions", "hr_questions",
                  "project_questions", "topics_to_prepare"]


def is_quota_error(error):
    text = str(error)
    return "429" in text or "RESOURCE_EXHAUSTED" in text
def has_enough_profile_info(profile_analysis):
    evidence = (
        len(profile_analysis.get("technical_skills", []))
        + len(profile_analysis.get("projects", []))
        + len(profile_analysis.get("experience", []))
    )
    return evidence >= 2

def run_agent(name, agent_function, required_keys, *inputs):
    problem = "unknown problem"
    for attempt in (1, 2):
        try:
            result = agent_function(*inputs)
            if not isinstance(result, dict):
                problem = "the answer was not a JSON object"
            else:
                missing = [key for key in required_keys if key not in result]
                if not missing:
                    return result, None
                problem = "missing keys: " + ", ".join(missing)
        except Exception as error:
            if is_quota_error(error):
                return None, (f"{name} stopped: free quota exhausted. "
                              "Wait for the quota to reset or use mock mode.")
            problem = str(error)
    return None, f"{name} failed after 2 attempts: {problem}"


def run_pipeline(profile_text, job_text):
    if not profile_text.strip():
        return {"error": "Profile text is empty. Paste your resume or LinkedIn profile."}
    if not job_text.strip():
        return {"error": "Job description is empty. Paste the job description."}

    job_analysis, error = run_agent("Job analyzer", analyze_job, JOB_KEYS, job_text)
    if error:
        return {"error": error}

    profile_analysis, error = run_agent(
        "Profile analyzer", analyze_profile, PROFILE_KEYS, profile_text)
    if error:
        return {"error": error}

    match_result, error = run_agent(
        "Job matcher", match_job_and_profile, MATCH_KEYS,
        job_analysis, profile_analysis)
    if error:
        return {"error": error}
    if not has_enough_profile_info(profile_analysis):
        return {
            "job_analysis": job_analysis,
            "profile_analysis": profile_analysis,
            "match_result": match_result,
            "improvements": None,
            "interview": None,
            "notice": ("Your profile has too little information for reliable "
                       "suggestions. Add your skills, projects and experience, "
                       "then analyze again."),
        }
    improvements, error = run_agent(
        "Profile improver", improve_profile, IMPROVE_KEYS,
        job_analysis, profile_analysis, match_result)
    if error:
        improvements = {"error": error}

    interview, error = run_agent(
        "Interview coach", prepare_interview, INTERVIEW_KEYS,
        job_analysis, profile_analysis, match_result)
    if error:
        interview = {"error": error}

    return {
        "job_analysis": job_analysis,
        "profile_analysis": profile_analysis,
        "match_result": match_result,
        "improvements": improvements,
        "interview": interview,
    }