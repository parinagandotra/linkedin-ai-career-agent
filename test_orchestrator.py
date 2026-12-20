from orchestrator import run_pipeline

profile = "Asha. Built a sales dashboard with Python and Excel. SQL queries. Team of four."
job = "Junior Data Analyst. Python, SQL, Excel. Good communication. Teamwork."

result = run_pipeline(profile, job)
print("Sections:", list(result.keys()))
print("Score:", result["match_result"]["match_score"])

bad = run_pipeline("   ", job)
print("Bad input:", bad)