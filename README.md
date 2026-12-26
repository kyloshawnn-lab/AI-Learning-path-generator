[README.md](https://github.com/user-attachments/files/36878697/README.md)
# 🎓 AI Learning Path Generator

A Streamlit web app that uses the Gemini API to create a personalised learning roadmap from your career goal, current skills and weekly study time.

## Features

- Choose a goal: AI Engineer, Machine Learning Engineer, Generative AI Engineer, Data Scientist or Software Engineer
- Enter your skill level, existing skills and study hours per week
- Get a phase-by-phase roadmap with topics, time estimates and practice projects
- Tick off completed topics and see your progress
- Ask the AI what to learn next

## Tech stack

Python, Streamlit, Google Gemini API (`google-genai`)

## Run it locally

1. Clone the repository:

   ```bash
   git clone https://github.com/kyloshawnn-lab/AI-Learning-path-generator.git
   cd AI-Learning-path-generator
   ```

2. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Create a file named `.streamlit/secrets.toml` with your own Gemini API key:

   ```toml
   GEMINI_API_KEY = "your-key-here"
   ```

   Never commit this file.

4. Start the app:

   ```bash
   streamlit run app.py
   ```

## Limitations

- Progress is not saved after you close or refresh the page.
- The progress checklist is a fixed set of AI topics and does not change with the generated roadmap.
- Roadmaps are AI-generated, so check the time estimates and advice before relying on them.

## How it was built

I set up the project and used AI to generate the code, then tested it, identified errors and directed revisions to fit my requirements.

## Author

Sravan Karthikeya: [LinkedIn](https://www.linkedin.com/in/sravan-karthikeya-chileveru-28ba20278/) | [GitHub](https://github.com/kyloshawnn-lab)
