import datetime
import json
import streamlit as st

def schedular_agent(topics, deadline):
    try:
        deadline_date = datetime.datetime.strptime(deadline, "%Y-%m-%d").date()
    except ValueError:
        raise ValueError("Invalid Date Format. Use YYYY-MM-DD.")
    
    today = datetime.date.today()
    days_remaining = (deadline_date - today).days
    if days_remaining <= 0:
        raise ValueError("Deadline must be a future date.")
    
    study_days = max(1, days_remaining // len(topics))
    study_plan = []
    current_day = today
    
    for topic in topics:
        end_day = current_day + datetime.timedelta(days=study_days - 1)
        study_plan.append({
            "topic": topic,
            "start_date": str(current_day),
            "end_date": str(end_day)
        })
        current_day = end_day + datetime.timedelta(days=1)
    return study_plan

def research_agent(topic):
    return [
        f"What is {topic}? - https://en.wikipedia.org/wiki/{topic.replace(' ', '_')}",
        f"YouTube videos on {topic} - https://www.youtube.com/results?search_query={topic.replace(' ', '+')}",
        f"Research papers on {topic} - https://scholar.google.com/scholar?q={topic.replace(' ', '+')}",
        f"Medium articles about {topic} - https://medium.com/search?q={topic.replace(' ', '+')}",
        f"Stack Overflow Q&A on {topic} - https://stackoverflow.com/search?q={topic.replace(' ', '+')}",
    ]

def summarize_agent(snippets):
    return " | ".join(snippets)

st.set_page_config(page_title="📚 Study Assistant", layout="centered")
st.title("📚 AI Study Assistant")
st.write("Plan your studies smartly. Enter your topics and a deadline, and I’ll generate a full study plan with research links.")

topics_input = st.text_area("Enter topics to study (comma-separated)")
deadline_input = st.date_input("Select your study deadline")

if st.button("Generate Study Plan"):
    topics = [t.strip() for t in topics_input.split(",") if t.strip()]
    if not topics:
        st.warning("⚠️ Please enter at least one topic.")
    else:
        try:
            study_plan = schedular_agent(topics, str(deadline_input))
        except ValueError as e:
            st.error(str(e))
        else:
            final_study_plan = []
            for item in study_plan:
                topic = item["topic"]
                st.subheader(f"📖 {topic}")
                st.write(f"📅 {item['start_date']} → {item['end_date']}")
                resources = research_agent(topic)
                summary = summarize_agent(resources)

                st.markdown("**🔗 Recommended Resources:**")
                for r in resources:
                    label, link = r.split(" - ")
                    st.markdown(f"- [{label}]({link})")

                item_output = {
                    "topic": topic,
                    "start_date": item["start_date"],
                    "end_date": item["end_date"],
                    "resources": resources,
                    "summary": summary
                }
                final_study_plan.append(item_output)

            # Save JSON output
            with open("study_assistant_output.json", "w") as f:
                json.dump(final_study_plan, f, indent=4)

            st.success("✅ Study plan generated and saved to `study_assistant_output.json`")
            st.download_button(
                label="📥 Download Study Plan (JSON)",
                data=json.dumps(final_study_plan, indent=4),
                file_name="study_assistant_output.json",
                mime="application/json"
            )
