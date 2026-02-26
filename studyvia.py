import streamlit as st
import requests

st.set_page_config(page_title="Studyvia", layout="centered")

st.title("Studyvia")
st.subheader("Academic Clarity Through AI")

# -------- Expand Common Abbreviations --------
def expand_topic(topic):
    topic = topic.lower()
    if topic == "ml":
        return "Machine Learning"
    elif topic == "ai":
        return "Artificial Intelligence"
    else:
        return topic


# -------- Fetch Wikipedia Summary --------
def fetch_wikipedia_summary(topic):
    try:
        headers = {"User-Agent": "StudyviaApp/1.0"}

        search_url = "https://en.wikipedia.org/w/api.php"
        search_params = {
            "action": "query",
            "list": "search",
            "srsearch": topic,
            "format": "json"
        }

        search_response = requests.get(search_url, params=search_params, headers=headers)
        search_data = search_response.json()

        if search_data["query"]["search"]:
            page_title = search_data["query"]["search"][0]["title"]

            # Avoid disambiguation pages
            if "may refer to" in page_title.lower():
                return "Please provide a more specific topic."

            summary_url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{page_title}"
            summary_response = requests.get(summary_url, headers=headers)

            if summary_response.status_code == 200:
                summary_data = summary_response.json()
                return summary_data.get("extract", "No information found.")
            else:
                return "Could not fetch summary."

        else:
            return "Topic not found."

    except:
        return "Error while fetching information."


# -------- Topic-Aware Quiz --------
def generate_quiz(topic, summary):

    topic_lower = topic.lower()

    if "color" in summary.lower() or topic_lower in ["pink", "red", "blue"]:
        return [
            f"What is {topic}?",
            f"What colors combine to form {topic}?",
            f"What emotions are associated with {topic}?",
            f"When was {topic} first used historically?",
            f"Where is {topic} commonly used?"
        ]

    elif "learning" in summary.lower() or "algorithm" in summary.lower():
        return [
            f"What is {topic}?",
            "What role does data play in this concept?",
            "What are the different types involved?",
            "How is it applied in real-world systems?",
            "What challenges exist in this field?"
        ]

    else:
        return [
            f"What is {topic}?",
            f"What are the key characteristics of {topic}?",
            f"Why is {topic} significant?",
            f"Where is {topic} applied or found?",
            f"Explain the importance of {topic}."
        ]


# -------- Summarize Notes --------
def summarize_text(text):
    sentences = text.split(". ")
    summary = ""

    for s in sentences[:5]:
        if len(s.strip()) > 20:
            summary += "- " + s.strip() + ".\n"

    return summary if summary else "Not enough content to summarize."


# -------- UI --------
option = st.radio(
    "Select Feature",
    ["Explain Topic", "Generate Quiz", "Summarize Notes"]
)

# -------- Explain --------
if option == "Explain Topic":
    topic = st.text_input("Enter Topic")

    if st.button("Explain"):
        if topic:
            topic = expand_topic(topic)
            result = fetch_wikipedia_summary(topic)
            st.write(result)
        else:
            st.warning("Please enter a topic.")


# -------- Quiz --------
elif option == "Generate Quiz":
    topic = st.text_input("Enter Topic")

    if st.button("Generate Quiz"):
        if topic:
            topic = expand_topic(topic)
            summary = fetch_wikipedia_summary(topic)

            st.subheader("Summary")
            st.write(summary)

            st.subheader("Quiz Questions")
            questions = generate_quiz(topic, summary)

            for i, q in enumerate(questions, 1):
                st.write(f"{i}. {q}")
        else:
            st.warning("Please enter a topic.")


# -------- Summarize --------
elif option == "Summarize Notes":
    notes = st.text_area("Paste your large text here")

    if st.button("Summarize"):
        if notes:
            result = summarize_text(notes)
            st.subheader("Summary")
            st.write(result)
        else:
            st.warning("Please paste your notes.")