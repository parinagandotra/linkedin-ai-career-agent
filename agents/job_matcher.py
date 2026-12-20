import json
from llm import ask_gemini

MOCK_RESPONSE = {
    "match_score": 75,
    "matching_skills": [
        {"skill": "Python", "evidence": "Built a sales dashboard using Python"},
        {"skill": "SQL", "evidence": "Comfortable with SQL queries"},
        {"skill": "teamwork", "evidence": "Worked in a team of four"},
    ],
    "partial_matches": [
        {
            "required": "Excel",
            "candidate_has": "Used Excel inside one dashboard project",
            "note": "Not listed as a skill; add it explicitly",
        }
    ],
    "missing_skills": ["communication (no evidence in profile)"],
    "summary": "Strong on Python and SQL; Excel and communication need clearer evidence.",
}


def match_job_and_profile(job_analysis, profile_analysis):
    job_text = json.dumps(job_analysis, indent=2)
    profile_text = json.dumps(profile_analysis, indent=2)

    prompt = f"""You are an experienced recruiter assessing a candidate.
Compare the JOB REQUIREMENTS with the CANDIDATE PROFILE below.

Rules:
- Base every judgment ONLY on the two inputs. Do not invent facts.
- A skill is a match only if the profile gives evidence for it.
- Put a skill in partial_matches if the evidence is weak, indirect,
  or only a related skill is shown.
- Put a required skill in missing_skills if there is no evidence at all.
- If a requirement offers alternatives (for example "Power BI or Tableau"), it is a match when the profile shows ANY ONE of them. Never list the other alternatives as missing.
- In the summary, mention ONLY skills, jobs, or projects that appear in the two inputs. Do not mention anything else, such as personal projects, unless the profile lists them.
- match_score is an integer from 0 to 100.
- Return ONLY JSON with exactly these keys:
  match_score (integer),
  matching_skills (list of objects with keys "skill" and "evidence"),
  partial_matches (list of objects with keys "required", "candidate_has", "note"),
  missing_skills (list of strings),
  summary (string, 2 to 3 sentences)

JOB REQUIREMENTS:
{job_text}

CANDIDATE PROFILE:
{profile_text}
"""
    return ask_gemini(prompt, MOCK_RESPONSE)