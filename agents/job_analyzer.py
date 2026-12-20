from llm import ask_gemini

MOCK_RESPONSE = {
    "job_title": "Junior Data Analyst",
    "required_technical_skills": ["Python", "SQL", "Excel"],
    "soft_skills": ["communication", "teamwork"],
    "qualifications": ["Bachelor's degree in a related field"],
    "experience_required": "0-2 years",
    "responsibilities": ["Clean and analyze data", "Build dashboards"],
}


def analyze_job(job_description):
    prompt = f"""You are an expert technical recruiter.
Read the job description below and extract its requirements.

Rules:
- Use ONLY information that appears in the job description.
- If something is not mentioned, use an empty list or "Not specified".
- If the job offers alternatives ("X or Y"), keep them together as ONE item, for example "Power BI or Tableau". Do not split alternatives into separate skills.
- Return ONLY JSON with exactly these keys:
  job_title (string),
  required_technical_skills (list of strings),
  soft_skills (list of strings),
  qualifications (list of strings),
  experience_required (string),
  responsibilities (list of strings)

JOB DESCRIPTION:
{job_description}
"""
    return ask_gemini(prompt, MOCK_RESPONSE)