import datetime
import json
from typing import List,Dict

def schedular_agent(topics: List[str], deadline:str) -> List[Dict]:
    try: 
        deadline_date =datetime.datetime.strptime(deadline, "%Y-%M-%d").date()
    except ValueError:
        raise ValueError("Invalid Date Frmat. Use YYYY-MM-DD.")

    today = datetime.date.today()
    days_remaining =(deadline_date- today).days
    if days_remaining <= 0:
        raise ValueError("Deadline must be a future Date.")
        
    study_days= max(1,days_remaining // len(topics))
    study_plan = []
    current_day = today

    for topic in topics:
        end_day = current_day + datetime.timedelta(days = study_days -1)
        study_plan.append({
            "topic": topic,
            "start_date": str(current_day),
            "end_date": str(end_day)
        })
        current_day = end_day + datetime.timedelta(days=1)
    return study_plan

def research_agent(topic: str) -> list[str]:
    return [
        f"What is {topic}? - https://en.wikipedia.org/wiki/{topic.replace(' ', '_')}",
        f"YouTube videos on {topic} - https://www.youtube.com/results?search_query={topic.replace(' ', '+')}",
        f"Research papers on {topic} - https://scholar.google.com/scholar?q={topic.replace(' ', '+')}",
        f"Medium articles about {topic} - https://medium.com/search?q={topic.replace(' ', '+')}"
    ]

def summarize_agent(snippets: List[str]) -> str:
    return " | ".join(snippets)
def run_study_assistant():
    topics_input = input("Enter topics to study (comma-separated): ")
    deadline_input = input("Enter your deadline (YYYY-MM-DD): ")
    topics = [topic.strip() for topic in topics_input.split(",") if topic.strip()]

    if not topics:
        print("No valid topics provided.")
        return

    try:
        study_plan = schedular_agent(topics, deadline_input)
    except ValueError as e:
        print(e)
        return
    final_study_plan = []

    for item in study_plan:
        topic = item["topic"]
        print(f"\nResearching resources for topic: {topic}")
        resources = research_agent(topic)
        summary = summarize_agent(resources)

        item_output = {
            "topic": topic,
            "start_date": item["start_date"],
            "end_date": item["end_date"],
            "resources": resources,
            "summary": summary
        }
        final_study_plan.append(item_output)
        print(f"Study Plan for {topic}:\n{summary}")

        with open("study_assistant_output.json", "w") as f:
            json.dump(final_study_plan, f, indent=4)

        print("\n Study plan saved to study_assistant_output.json")

if __name__ == "__main__":
    run_study_assistant()