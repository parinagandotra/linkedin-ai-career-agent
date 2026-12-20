import os
import streamlit as st
from orchestrator import run_pipeline


def show_list(items):
    if items:
        for item in items:
            st.write("- " + item)
    else:
        st.write("None")


def show_match(match_result):
    st.subheader("Job match analysis")

    score = match_result["match_score"]
    st.metric("Match score (AI estimate)", f"{score}/100")
    st.progress(min(max(score, 0), 100) / 100)
    st.write(match_result["summary"])

    st.markdown("**Matching skills**")
    if match_result["matching_skills"]:
        for item in match_result["matching_skills"]:
            st.write(f"- {item['skill']}: {item['evidence']}")
    else:
        st.write("None")

    st.markdown("**Partial matches**")
    if match_result["partial_matches"]:
        for item in match_result["partial_matches"]:
            st.write(f"- {item['required']}: {item['candidate_has']} ({item['note']})")
    else:
        st.write("None")

    st.markdown("**Missing skills**")
    show_list(match_result["missing_skills"])


def show_improvements(improvements):
    st.subheader("Profile improvement suggestions")

    if improvements is None:
        st.info("Skipped because the profile has too little information.")
        return
    if "error" in improvements:
        st.error(improvements["error"])
        return

    st.markdown("**Headline options**")
    show_list(improvements["headline_suggestions"])

    st.markdown("**About section**")
    st.write(improvements["about_section"])

    st.markdown("**Skills to highlight**")
    show_list(improvements["skills_to_highlight"])

    st.markdown("**Project descriptions**")
    for item in improvements["project_improvements"]:
        st.write(f"Before: {item['original']}")
        st.write(f"After: {item['improved']}")
        st.caption(item["note"])

    st.markdown("**Add only if true**")
    show_list(improvements["add_only_if_true"])
    st.caption("Review every suggestion. Never claim something that is not true.")


def show_questions(title, questions):
    st.markdown(f"**{title}**")
    for item in questions:
        with st.expander(item["question"]):
            st.write(item["suggested_answer"])


def show_interview(interview):
    st.subheader("Interview preparation")

    if interview is None:
        st.info("Skipped because the profile has too little information.")
        return
    if "error" in interview:
        st.error(interview["error"])
        return

    show_questions("Technical questions", interview["technical_questions"])
    show_questions("HR questions", interview["hr_questions"])
    show_questions("Project questions", interview["project_questions"])

    st.markdown("**Topics to prepare**")
    show_list(interview["topics_to_prepare"])


def show_results(result):
    show_match(result["match_result"])

    if result.get("notice"):
        st.warning(result["notice"])

    show_improvements(result["improvements"])
    show_interview(result["interview"])

    with st.expander("Raw data (for debugging)"):
        st.json(result)


st.set_page_config(page_title="LinkedIn AI Career Agent", layout="wide")

st.title("LinkedIn AI Career Agent")
st.write("Paste your profile and a job description to get an analysis.")

use_mock = st.sidebar.checkbox("Mock mode (no API requests used)", value=True)
if not use_mock:
    st.sidebar.warning("Real mode: one analysis uses about 5 Gemini requests.")

profile_text = st.text_area("Your LinkedIn profile or resume text", height=250)
job_text = st.text_area("Job description", height=250)

if st.button("Analyze"):
    os.environ["USE_MOCK"] = "true" if use_mock else "false"

    with st.spinner("The agents are working..."):
        result = run_pipeline(profile_text, job_text)

    if "error" in result:
        st.error(result["error"])
    else:
        st.success("Analysis complete!")
        show_results(result)