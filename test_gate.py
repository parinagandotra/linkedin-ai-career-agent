from orchestrator import has_enough_profile_info

thin = {"technical_skills": [], "projects": [], "experience": []}
enough = {"technical_skills": ["Python", "SQL"], "projects": [], "experience": []}

print("Thin profile enough?", has_enough_profile_info(thin))
print("Rich profile enough?", has_enough_profile_info(enough))