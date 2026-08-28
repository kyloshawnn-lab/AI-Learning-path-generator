import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

# --------------------------------------------------
# LOAD GEMINI API KEY
# --------------------------------------------------

import streamlit as st
import os

try:
    GEMINI_API_KEY = st.secrets["GEMINI_API_KEY"]
except:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    st.error("Gemini API key not found.")
    st.stop()
client = genai.Client(api_key=GEMINI_API_KEY)


# --------------------------------------------------
# PAGE SETTINGS
# --------------------------------------------------

st.set_page_config(
    page_title="AI Learning Path Generator",
    page_icon="🎓",
    layout="wide"
)


# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.title("🎓 AI Learning Path Generator")

st.write(
    "Create a personalized learning roadmap based on "
    "your career goals, current skills and available study time."
)

st.divider()


# --------------------------------------------------
# STUDENT PROFILE
# --------------------------------------------------

st.header("👤 Student Profile")

name = st.text_input(
    "Your Name",
    placeholder="Enter your name"
)

career_goal = st.selectbox(
    "What do you want to become?",
    [
        "AI Engineer",
        "Machine Learning Engineer",
        "Generative AI Engineer",
        "Data Scientist",
        "Software Engineer"
    ]
)

level = st.selectbox(
    "What is your current skill level?",
    [
        "Beginner",
        "Intermediate",
        "Advanced"
    ]
)

skills = st.text_area(
    "What skills do you already know?",
    placeholder="Example: Python, SQL, basic Machine Learning"
)

study_hours = st.slider(
    "How many hours can you study per week?",
    min_value=1,
    max_value=40,
    value=10
)


# --------------------------------------------------
# AI LEARNING PATH FUNCTION
# --------------------------------------------------

def generate_learning_path(
    career_goal,
    level,
    skills,
    study_hours
):

    prompt = f"""
You are an expert AI career mentor and personalized learning advisor.

Create a practical and personalized learning roadmap for a student.

STUDENT INFORMATION

Career Goal:
{career_goal}

Current Skill Level:
{level}

Existing Skills:
{skills}

Available Study Time:
{study_hours} hours per week.


YOUR TASK

Create a personalized learning path that helps this student
reach their career goal.

IMPORTANT REQUIREMENTS:

1. Analyze the student's existing skills.

2. Do not unnecessarily repeat skills that the student
   already knows.

3. Divide the roadmap into logical learning phases.

4. Put the topics in the correct learning order.

5. For every phase provide:
   - Phase name
   - Topics to learn
   - Why the phase is important
   - Approximate time required
   - One practical project

6. Make the roadmap realistic for someone studying
   {study_hours} hours per week.

7. Include beginner-friendly explanations where necessary.

8. Include practical projects instead of only theory.

9. Include a final capstone project.

10. Clearly identify what the student should learn FIRST.

11. Mention important tools or technologies the student
    should become familiar with.

12. Keep the roadmap focused on employable skills.

FORMAT YOUR ANSWER LIKE THIS:

# Personalized Learning Path

## 🎯 Career Goal
Explain the student's goal briefly.

## 📊 Current Level
Explain their current starting point.

## 🗺️ Recommended Roadmap

### Phase 1 — [Name]

Topics:
- Topic 1
- Topic 2
- Topic 3

Why it matters:
Explain briefly.

Estimated time:
X weeks

Practical project:
Describe one project.

### Phase 2 — [Name]

Topics:
- Topic 1
- Topic 2
- Topic 3

Why it matters:
Explain briefly.

Estimated time:
X weeks

Practical project:
Describe one project.

Continue with the remaining phases.

## 🚀 Final Capstone Project

Give one realistic project combining the skills learned.

## ⭐ What Should I Learn First?

Clearly state the first topic the student should start with
and explain why.

Keep the response organized, practical and easy for a student
to follow.
"""

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    return response.text


# --------------------------------------------------
# GENERATE LEARNING PATH BUTTON
# --------------------------------------------------

if st.button(
    "🚀 Generate My Learning Path",
    type="primary"
):

    if name.strip() == "":
        st.warning("⚠️ Please enter your name.")

    elif skills.strip() == "":
        st.warning("⚠️ Please enter the skills you already know.")

    else:

        with st.spinner(
            "🤖 AI is creating your personalized learning path..."
        ):

            try:

                roadmap = generate_learning_path(
                    career_goal,
                    level,
                    skills,
                    study_hours
                )

                st.session_state["roadmap"] = roadmap

            except Exception as e:

                st.error(
                    "Something went wrong while generating "
                    "your learning path."
                )

                st.code(str(e))


# --------------------------------------------------
# DISPLAY GENERATED ROADMAP
# --------------------------------------------------

if "roadmap" in st.session_state:

    st.divider()

    st.header("🗺️ Your Personalized Learning Path")

    st.markdown(
        st.session_state["roadmap"]
    )


# --------------------------------------------------
# PROGRESS TRACKER
# --------------------------------------------------

st.divider()

st.header("📊 Learning Progress")

st.write(
    "Use the checkboxes below to track the topics you have completed."
)

topics = [
    "Python",
    "Mathematics",
    "Machine Learning",
    "Deep Learning",
    "Generative AI",
    "RAG",
    "AI Agents",
    "Deployment"
]

completed_topics = []

for topic in topics:

    if st.checkbox(topic):

        completed_topics.append(topic)


# --------------------------------------------------
# PROGRESS CALCULATION
# --------------------------------------------------

total_topics = len(topics)

completed_count = len(completed_topics)

progress = completed_count / total_topics

st.progress(progress)

st.write(
    f"### Progress: {int(progress * 100)}%"
)

if completed_count == 0:

    st.info(
        "Start learning and check the topics you complete."
    )

elif completed_count < total_topics:

    st.success(
        f"Great progress! You have completed "
        f"{completed_count} out of {total_topics} topics."
    )

else:

    st.success(
        "🎉 Congratulations! You have completed the entire roadmap!"
    )


# --------------------------------------------------
# AI NEXT TOPIC RECOMMENDATION
# --------------------------------------------------

st.divider()

st.header("🧠 AI Learning Recommendation")

st.write(
    "Ask the AI what you should learn next based on your progress."
)


if st.button(
    "🎯 What Should I Learn Next?"
):

    if not completed_topics:

        st.warning(
            "Complete at least one topic before asking "
            "for your next recommendation."
        )

    else:

        completed_text = ", ".join(
            completed_topics
        )

        recommendation_prompt = f"""
You are an AI learning advisor.

The student's career goal is:

{career_goal}

The student has completed these topics:

{completed_text}

The student currently has access to this learning roadmap:

{st.session_state.get("roadmap", "No roadmap available.")}

Based on their completed topics:

1. Recommend the SINGLE most appropriate next topic.

2. Explain why they should learn it next.

3. Explain what prerequisite knowledge they need.

4. Give them one small practical task.

5. Estimate how many hours they should spend on it.

Keep the response concise and practical.

Use this format:

## 🎯 Recommended Next Topic

Topic:

## 💡 Why You Should Learn It

Explanation:

## 🛠️ Practical Task

Task:

## ⏱️ Suggested Study Time

Time:
"""

        with st.spinner(
            "🧠 AI is analyzing your progress..."
        ):

            try:

                recommendation = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=recommendation_prompt
                )

                st.markdown(
                    recommendation.text
                )

            except Exception as e:

                st.error(
                    "Unable to generate recommendation."
                )

                st.code(str(e))


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "🎓 AI Learning Path Generator | "
    "Personalized learning powered by Generative AI"
)