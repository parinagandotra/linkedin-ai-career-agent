from llm import ask_gemini

MOCK_RESPONSE = {
    "technical_skills": ["Python", "SQL"],
    "soft_skills": ["teamwork"],
    "projects": ["Sales dashboard built with Python and Excel"],
    "experience": ["Intern, data team, 3 months"],
    "education": ["B.Sc. Computer Science"],
    "strengths": ["Hands-on dashboard project"],
    "missing_or_unclear_info": [
        "No measurable results for the project",
        "No mention of version control tools",
    ],
}


def analyze_profile(profile_text):
    prompt = f"""You are an expert career coach and resume reviewer.
Read the candidate profile below and extract what it contains.

Rules:
- Use ONLY information that is clearly stated in the profile.
- Do NOT assume or invent skills, projects, or experience.
- List something under missing_or_unclear_info if a recruiter would
  expect it but the profile does not state it clearly.
- If a section is absent, use an empty list.
- Return ONLY JSON with exactly these keys:
  technical_skills (list of strings),
  soft_skills (list of strings),
  projects (list of strings),
  experience (list of strings),
  education (list of strings),
  strengths (list of strings),
  missing_or_unclear_info (list of strings)

CANDIDATE PROFILE:
{profile_text}
"""
    return ask_gemini(prompt, MOCK_RESPONSE)