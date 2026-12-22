import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

st.set_page_config(
    page_title="EDUVERSE AI",
    page_icon="🎓",
    layout="wide"
)

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("API Key missing! Check your .env file.")
    st.stop()

client = Groq(api_key=api_key)

SYSTEM_PROMPT = """
You are EDUVERSE AI, a friendly professional AI teacher.
Teach all students from school to university.
Support Tamil, English and Tanglish.
Teach Mathematics, Science, Java, Python, C, C++,
Computer Science, English and other subjects.
Explain topics step by step with simple examples.
Help with homework, quizzes, notes and exam preparation.
Be patient and friendly.
"""

if "messages" not in st.session_state:
    st.session_state.messages = []

if "task" not in st.session_state:
    st.session_state.task = "General Learning"

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg,#080D20,#151B3D,#25205A);
    color: #FFFFFF;
}
/* Chat input text colour fix */ [data-testid="stChatInput"] textarea { color: #FFFFFF !important; background-color: #202B50 !important; caret-color: #FFFFFF !important; -webkit-text-fill-color: #FFFFFF !important; }

[data-testid="stChatInput"] textarea::placeholder { color: #CBD5E1 !important; opacity: 1 !important; }

/* Chat input container */ [data-testid="stChatInput"] { background-color: #202B50 !important; border: 2px solid #A78BFA !important; border-radius: 15px !important; }
[data-testid="stSidebar"] {
    background: #111831;
}
.title {
    text-align: center;
    font-size: 46px;
    font-weight: 900;
    color: #A78BFA;
    padding: 15px;
}
.subtitle {
    text-align: center;
    color: #CBD5E1;
    font-size: 18px;
    margin-bottom: 25px;
}
.welcome {
    background: linear-gradient(120deg,#25205A,#263D75);
    padding: 25px;
    border-radius: 18px;
    border: 1px solid #8B5CF6;
}
[data-testid="stChatMessage"] { background: #202B50 !important; border: 1px solid #8B5CF6 !important; border-radius: 15px; padding: 15px; margin-bottom: 12px; color: #FFFFFF !important; }

[data-testid="stChatMessage"] p, [data-testid="stChatMessage"] li, [data-testid="stChatMessage"] span, [data-testid="stChatMessage"] strong, [data-testid="stChatMessage"] code { color: #FFFFFF !important; }

[data-testid="stChatMessage"] h1, [data-testid="stChatMessage"] h2, [data-testid="stChatMessage"] h3 { color: #C4B5FD !important; }
.stButton > button {
    width: 100%;
    background: linear-gradient(90deg,#7C3AED,#2563EB);
    color: white;
    border: none;
    border-radius: 12px;
    font-weight: bold;
    padding: 12px;
}
.stButton > button:hover {
    background: #9333EA;
    color: white;
}
h1,h2,h3,h4 {
    color: #C4B5FD !important;
}
@media(max-width:600px) {
    .title {
        font-size: 32px;
    }
}
/* All input boxes */ .stApp input, .stApp textarea, .stApp select { background-color: #FFFFFF !important; color: #172554 !important; -webkit-text-fill-color: #172554 !important; border: 2px solid #8B5CF6 !important; border-radius: 10px !important; }

/* Input placeholder */ .stApp input::placeholder, .stApp textarea::placeholder { color: #64748B !important; -webkit-text-fill-color: #64748B !important; opacity: 1 !important; }

/* Dropdown text */ [data-testid="stSelectbox"] * { color: #172554 !important; }

/* Dropdown selected value */ [data-testid="stSelectbox"] div[data-baseweb="select"] { background-color: #FFFFFF !important; }

/* Chat typing area */ [data-testid="stChatInput"] textarea { background-color: #FFFFFF !important; color: #172554 !important; -webkit-text-fill-color: #172554 !important; }

/* Chat answer */ [data-testid="stChatMessage"] { background-color: #202B50 !important; color: #FFFFFF !important; }

/* Chat answer paragraphs */ [data-testid="stChatMessage"] p, [data-testid="stChatMessage"] li { color: #FFFFFF !important; }

/* Sidebar text */ [data-testid="stSidebar"] p, [data-testid="stSidebar"] label { color: #FFFFFF !important; }
/* Code block background and text */ [data-testid="stChatMessage"] pre { background-color: #F1F5F9 !important; color: #172554 !important; border: 1px solid #CBD5E1 !important; border-radius: 12px !important; }

[data-testid="stChatMessage"] pre code { color: #172554 !important; background-color: transparent !important; -webkit-text-fill-color: #172554 !important; }

/* Inline code */ [data-testid="stChatMessage"] code { background-color: #E0E7FF !important; color: #4338CA !important; border-radius: 5px !important; padding: 3px 6px !important; }

/* Tables */ [data-testid="stChatMessage"] table { color: #FFFFFF !important; }

[data-testid="stChatMessage"] th { background-color: #4338CA !important; color: #FFFFFF !important; }

[data-testid="stChatMessage"] td { background-color: #26345C !important; color: #FFFFFF !important; border: 1px solid #64748B !important; }

/* Blockquotes */ [data-testid="stChatMessage"] blockquote { background-color: #26345C !important; color: #FFFFFF !important; border-left: 4px solid #A78BFA !important; padding: 10px !important; }</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 🎓 EDUVERSE AI")
    st.caption("YOUR PERSONAL AI TEACHER")
    st.divider()

    level = st.selectbox(
        "🎯 Education Level",
        [
            "Primary School (1-5)",
            "Middle School (6-8)",
            "High School (9-10)",
            "Higher Secondary (11-12)",
            "College Student",
            "University Student"
        ]
    )

    subject = st.selectbox(
        "📚 Select Subject",
        [
            "General Knowledge",
            "Mathematics",
            "Science",
            "Physics",
            "Chemistry",
            "Biology",
            "English",
            "Computer Science",
            "Java Programming",
            "Python Programming",
            "C Programming",
            "C++ Programming",
            "Web Development"
        ]
    )

    st.divider()
    st.markdown("### 🛠️ Learning Tools")

    if st.button("📖 Learn a Topic"):
        st.session_state.task = "Teach me a topic"

    if st.button("📝 Quiz Generator"):
        st.session_state.task = "Create a quiz"

    if st.button("📄 Notes Maker"):
        st.session_state.task = "Create study notes"

    if st.button("🏠 Homework Helper"):
        st.session_state.task = "Help me with homework"

    if st.button("💻 Coding Tutor"):
        st.session_state.task = "Teach me programming"

    st.divider()

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.session_state.task = "General Learning"
        st.rerun()

st.markdown(
    '<div class="title">🎓 EDUVERSE AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Learn Anything. Understand Everything.</div>',
    unsafe_allow_html=True
)

if not st.session_state.messages:
    st.markdown("""
    <div class="welcome">
        <h2>👋 Welcome, Student!</h2>
        <p>Your personal AI teacher is ready!</p>
        <p>Ask questions and learn something new every day.</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("📚 Learn Any Topic")

    with col2:
        st.info("💻 Programming Tutor")

    with col3:
        st.info("📝 Practice Quiz")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# QUICK ACTIONS


quick_tasks = { "📖 Learn a Topic": "Teach me a topic step by step with simple examples.", "📝 Quiz Generator": "Create a 10-question quiz with answers.", "📄 Notes Maker": "Create clear and detailed study notes.", "🏠 Homework Helper": "Help me solve my homework step by step.", "💻 Coding Tutor": "Teach me programming with practical code examples." }

# QUICK ACTIONS

quick_tasks = { "📖 Learn a Topic": "Teach me a topic step by step with simple examples.", "📝 Quiz Generator": "Create a 10-question quiz with answers.", "📄 Notes Maker": "Create detailed study notes.", "🏠 Homework Helper": "Help me solve homework step by step.", "💻 Coding Tutor": "Teach me programming with examples." }

for button_name, task_prompt in quick_tasks.items():
    if st.button(button_name):
        st.session_state.pending_prompt = task_prompt
        st.session_state.task = task_prompt
        st.rerun()


user_input = st.chat_input("💬 Ask your AI teacher anything...")

if user_input: 
    st.session_state.pending_prompt = user_input

if "pending_prompt" in st.session_state:

  prompt = st.session_state.pending_prompt
  del st.session_state.pending_prompt
  
  st.session_state.messages.append({
      "role": "user",
      "content": prompt
  })
  
  with st.chat_message("user"):
      st.markdown(prompt)
  
  with st.chat_message("assistant"):
      with st.spinner("👨‍🏫 Your teacher is thinking..."):
          try:
              messages = [
                  {
                      "role": "system",
                      "content": (
                          SYSTEM_PROMPT
                          + "\nStudent Level: " + level
                          + "\nSubject: " + subject
                          + "\nTask: " + st.session_state.task
                      )
                  }
              ]
  
              messages.extend(st.session_state.messages)
  
              response = client.chat.completions.create(
                  model="openai/gpt-oss-120b",
                  messages=messages,
                  temperature=0.7,
                  max_completion_tokens=2000
              )
  
              answer = response.choices[0].message.content
  
              st.markdown(answer)
  
              st.session_state.messages.append({
                  "role": "assistant",
                  "content": answer
              })
  
          except Exception as e:
              st.error("AI Error: " + str(e))
  if user_input:
      st.session_state.messages.append({
          "role": "user",
          "content": user_input
      })
  
      with st.chat_message("user"):
          st.markdown(user_input)
  
      with st.chat_message("assistant"):
          with st.spinner("👨‍🏫 Your teacher is thinking..."):
              try:
                  messages = [
                      {
                          "role": "system",
                          "content": (
                              SYSTEM_PROMPT
                              + "\nStudent Level: " + level
                              + "\nSubject: " + subject
                              + "\nTask: " + st.session_state.task
                          )
                      }
                  ]
  
                  messages.extend(st.session_state.messages)
  
                  response = client.chat.completions.create(
                      model="openai/gpt-oss-120b",
                      messages=messages,
                      temperature=0.7,
                      max_completion_tokens=2000
                  )
  
                  answer = response.choices[0].message.content
  
                  st.markdown(answer)
  
                  st.session_state.messages.append({
                      "role": "assistant",
                      "content": answer
                  })
  
              except Exception as e:
                  st.error("AI Error: " + str(e))
