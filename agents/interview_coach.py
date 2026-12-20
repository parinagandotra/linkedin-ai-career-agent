import json
from llm import ask_gemini

MOCK_RESPONSE = {
    "technical_questions": [
        {
            "question": "How would you use SQL to find the top 5 products by sales?",
            "suggested_answer": "Explain a query that groups by product, sums sales, "
                                "orders descending and limits to 5, linking it to your "
                                "SQL experience from your dashboard project.",
        }
    ],
    "hr_questions": [
        {
            "question": "Tell me about a time you worked in a team.",
            "suggested_answer": "Describe your team of four on the data project: "
                                "your role, how you shared work, and the outcome.",
        }
    ],
    "project_questions": [
        {
            "question": "Walk me through your sales dashboard project.",
            "suggested_answer": "Cover the goal, the Python and Excel tools you used, "
                                "what you built and what you learned.",
        }
    ],
    "topics_to_prepare": [
        "SQL joins and aggregation",
        "Explaining your dashboard project clearly",
        "Examples of communicating findings",
    ],
}


def prepare_interview(job_analysis, profile_analysis, match_result):
    job_text = json.dumps(job_analysis, indent=2)
    profile_text = json.dumps(profile_analysis, indent=2)
    match_text = json.dumps(match_result, indent=2)

    prompt = f"""You are an interview coach.
Prepare this candidate for an interview for the target job.

STRICT RULES:
- Questions must relate to the JOB REQUIREMENTS.
- Suggested answers must be based ONLY on facts in the CANDIDATE PROFILE.
- NEVER invent experience, projects, tools, or results.
- Do NOT claim a career stage, interest, or background that the profile does not state.
- Write each suggested_answer in exactly two parts: (1) one or two sentences restating ONLY facts stated in the CANDIDATE PROFILE; (2) a bracketed placeholder asking the candidate to add specifics, such as [add what you actually did]. Do NOT describe any process, steps, methods, or results that the profile does not state.
- If the candidate has no evidence for a skill, the suggested answer must
  honestly say so and show how to be honest and describe a learning plan.
- Pay extra attention to missing_skills in the MATCH RESULT, since an
  interviewer is likely to probe them.
- Return ONLY JSON with exactly these keys:
  technical_questions (list of 3 objects with keys "question" and "suggested_answer"),
  hr_questions (list of 3 objects with keys "question" and "suggested_answer"),
  project_questions (list of 2 objects with keys "question" and "suggested_answer"),
  topics_to_prepare (list of strings)

JOB REQUIREMENTS:
{job_text}

CANDIDATE PROFILE:
{profile_text}

MATCH RESULT:
{match_text}
"""
    return ask_gemini(prompt, MOCK_RESPONSE)