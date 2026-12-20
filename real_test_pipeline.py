import os

os.environ["USE_MOCK"] = "false"

from orchestrator import run_pipeline

profile_text = """
Asha Rao
B.Sc. Computer Science, 2025.
Data intern, 6 months, at a retail company's analytics team.
Built a weekly sales dashboard in Power BI using SQL queries and Python (pandas)
to clean the data. Used Excel for quick checks.
Skills: Python, SQL, Power BI, Excel.
"""

job_text = """
Data Analyst, Retail Analytics team.
You will clean and analyze sales data, build weekly dashboards and
present findings to the marketing team.
Requirements: 1-3 years of experience, strong SQL and Python (pandas),
experience with Power BI or Tableau. Excellent communication skills and
the ability to work independently. Bachelor's degree in a quantitative field.
"""

print("REAL MODE: this uses about 5 Gemini requests")
result = run_pipeline(profile_text, job_text)

if "error" in result:
    print("ERROR:", result["error"])
else:
    match = result["match_result"]
    print("\nSCORE:", match["match_score"])
    print("MATCHING:", [m["skill"] for m in match["matching_skills"]])
    print("PARTIAL:", [p["required"] for p in match["partial_matches"]])
    print("MISSING:", match["missing_skills"])
    print("SUMMARY:", match["summary"])

    improvements = result["improvements"]
    if improvements:
        print("\nHEADLINES:", improvements["headline_suggestions"])
        print("ABOUT:", improvements["about_section"])
        print("ADD ONLY IF TRUE:", improvements["add_only_if_true"])

    interview = result["interview"]
    if interview:
        first = interview["technical_questions"][0]
        print("\nQUESTION:", first["question"])
        print("ANSWER:", first["suggested_answer"])

    if result.get("notice"):
        print("\nNOTICE:", result["notice"])