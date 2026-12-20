import json
from llm import ask_gemini

MOCK_RESPONSE = {
    "headline_suggestions": [
        "Aspiring Data Analyst | Python, SQL, Excel | Built a sales dashboard",
        "B.Sc. Computer Science Graduate | Data Analysis with Python and SQL",
    ],
    "about_section": (
        "Computer Science graduate with hands-on data experience from a "
        "3-month data team internship. Built a sales dashboard using Python "
        "and Excel and write SQL queries. Enjoy working in teams."
    ),
    "skills_to_highlight": ["Python", "SQL", "Excel", "Data dashboards"],
    "project_improvements": [
        {
            "original": "Sales dashboard built with Python and Excel",
            "improved": "Built a sales dashboard using Python and Excel to "
                        "[add your real result, e.g. what it helped the team do]",
            "note": "Add a measurable outcome only if it is true",
        }
    ],
    "add_only_if_true": [
        "Any measurable result from the dashboard project",
        "Examples of communicating findings to others",
    ],
}


def improve_profile(job_analysis, profile_analysis, match_result):
    job_text = json.dumps(job_analysis, indent=2)
    profile_text = json.dumps(profile_analysis, indent=2)
    match_text = json.dumps(match_result, indent=2)

    prompt = f"""You are a LinkedIn profile coach.
Suggest improvements so this candidate's profile fits the target job.

STRICT RULES:
- Use ONLY facts found in the CANDIDATE PROFILE and MATCH RESULT.
- NEVER invent skills, tools, projects, experience, employers,
  numbers, or achievements.
- Where a measurable result would help but is not provided, write a
  placeholder like [add your real result] instead of making one up.
- List anything the candidate could add, if it is true, under add_only_if_true.
- Only recommend highlighting skills the candidate demonstrably has.
- If the profile contains very little information, do NOT write a headline or About section as if the candidate had experience. List what is missing instead.
- Do NOT add feelings or personality traits (for example "passionate" or "motivated") that the profile does not state.
- Describe skills only with facts and words found in the profile. Do NOT use level or trait words such as proficient, expert, expertise, strong, skilled, committed, or passionate unless the profile itself uses them.
- Do NOT write a headline that states a job title the candidate does not currently hold. Use wording such as "Aspiring" or "Graduate" instead.
- Return ONLY JSON with exactly these keys:
  headline_suggestions (list of 2 to 3 strings),
  about_section (string, 3 to 4 sentences),
  skills_to_highlight (list of strings),
  project_improvements (list of objects with keys "original", "improved", "note"),
  add_only_if_true (list of strings)

JOB REQUIREMENTS:
{job_text}

CANDIDATE PROFILE:
{profile_text}

MATCH RESULT:
{match_text}
"""
    return ask_gemini(prompt, MOCK_RESPONSE)