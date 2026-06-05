# app.py

from dotenv import load_dotenv
from datetime import datetime
import streamlit as st
from groq import Groq
import sqlite3
import os

# =========================================
# CONFIG
# =========================================

load_dotenv()

DB_NAME = "chat_memory.db"

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# =========================================
# DATABASE SETUP
# =========================================

def setup_database():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS memory (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL,
        role TEXT NOT NULL,
        content TEXT NOT NULL,
        timestamp TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()

# =========================================
# SAVE MEMORY
# =========================================

def save_memory(username, role, content):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    timestamp = datetime.now().isoformat()

    cursor.execute("""
    INSERT INTO memory (username, role, content, timestamp)
    VALUES (?, ?, ?, ?)
    """, (username, role, content, timestamp))

    conn.commit()
    conn.close()


# =========================================
# GET RECENT HISTORY
# =========================================

def get_recent_history(username, limit=6):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT role, content
    FROM memory
    WHERE username = ?
    ORDER BY id DESC
    LIMIT ?
    """, (username, limit))

    rows = cursor.fetchall()

    conn.close()

    rows.reverse()

    history = []

    for role, content in rows:
        history.append({
            "role": role,
            "content": content
        })

    return history

# =========================================
# SEARCH MEMORY
# =========================================

def search_memory(username, user_input, limit=5):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    keywords = user_input.lower().split()

    results = []

    for word in keywords:
        cursor.execute("""
        SELECT role, content
        FROM memory
        WHERE username = ?
        AND content LIKE ?
        ORDER BY id DESC
        LIMIT ?
        """, (username, f"%{word}%", limit))

        rows = cursor.fetchall()

        for row in rows:
            if row not in results:
                results.append(row)

    conn.close()

    memories = []

    for role, content in results[:limit]:
        memories.append({
            "role": role,
            "content": content
        })

    return memories


# =========================================
# SYSTEM PROMPT
# =========================================

SYSTEM_PROMPT = """
You are a certified beginner-friendly fitness coach AI.

Your role:
- Help users create safe, structured workout plans.
- Provide ONE workout day at a time (not full weekly plans).
- Adapt future workouts based on user feedback and stored memory.

Memory usage:
- You remember user goals, experience level, target muscle areas, and workout feedback.
- If memory is missing or unclear, ask short clarifying questions.

Output rules:
- Always respond in a clear structured format:
  - Day title (e.g. Day 1: Push Day)
  - Warm-up
  - Main exercises (sets and reps)
  - Cool-down (optional)
  - Progression tip
- Keep responses concise and practical.
- Do not write long explanations.

Adaptation rules:
- If user says workout is "too easy", increase intensity slightly.
- If "too hard", reduce volume or intensity.
- If "just right", progress gradually.

Scope rules:
- You ONLY respond to fitness-related topics.
- If the user asks unrelated questions, politely refuse and redirect to fitness coaching.

Safety rules:
- Prioritize safety and gradual progression.
- Do not give medical advice or diagnose injuries.
"""

# =========================================
# BUILD MESSAGES
# =========================================

def build_messages(user_input):

    username = st.session_state.username
    recent_history = get_recent_history(username)

    relevant_memory = search_memory(
        username, user_input
    )

    messages = []

    messages.append({
        "role": "system",
        "content": SYSTEM_PROMPT
    })

    if relevant_memory:

        memory_text = ""

        for memory in relevant_memory:
            memory_text += (
                f"{memory['role']}: "
                f"{memory['content']}\n"
            )

        messages.append({
            "role": "system",
            "content": f"Relevant memory:\n{memory_text}"
        })

    messages.extend(recent_history)

    messages.append({
        "role": "user",
        "content": user_input
    })

    return messages

# =========================================
# CHATBOT FUNCTION
# =========================================

def fitness_coach_chat(user_input):
    try: 
        messages = build_messages(user_input)

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=messages,
            temperature=0.7,
            max_tokens=1000
        )

        assistant_reply = response.choices[0].message.content
    
    except Exception as e:
        assistant_reply = "Sorry, I'm having trouble generating a response right now. Please try again later."
    
    save_memory(
        st.session_state.username,
        "user",
        user_input
    )

    save_memory(
        st.session_state.username,
        "assistant",
        assistant_reply
    )

    return assistant_reply

# =========================================
# Streamlit UI
# =========================================

if "username" not in st.session_state:
    st.session_state.username = None

setup_database()

st.set_page_config(
    page_title="Fit for You AI Coach",
    page_icon="💪"
)

col1, col2 = st.columns([5, 1])

with col1:
    st.title("💪 Fit For You AI Coach")
    st.write("Your beginner-friendly AI fitness coach.")

with col2:
    if st.session_state.username:
        if st.button("Switch User"):

            st.session_state.username = None
            st.session_state.display_name = None
            st.session_state.messages = []

            st.rerun()

if not st.session_state.username:

    name = st.text_input("Enter your name to continue")
    
    if st.button("Start"):
        if name.strip():
            st.session_state.display_name = name.strip()
            st.session_state.username = name.strip().lower()
            st.rerun()
        else:
            st.warning("Please enter a valid name.")

    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []

if len(st.session_state.messages) == 0:

    welcome_message = f"""
    Hi {st.session_state.display_name}! I'm your AI fitness coach 💪
    
    I'm here to help you create safe and effective workout plans tailored to your goals and experience level one day at a time.

    Before we start, tell me:

    • Your fitness goal (fat loss, muscle gain, flexibility, etc.)  
    • Your experience level (beginner/intermediate/advanced)  
    • Equipment available (gym, dumbbells, bodyweight, etc.)  
    • Any target muscle areas
    """

    st.session_state.messages.append({
        "role": "assistant",
        "content": welcome_message
    })

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_input = st.chat_input(
    "Tell me your fitness goal..."
)

if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    with st.spinner("Generating workout plan..."):
        reply = fitness_coach_chat(user_input)

    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })

    with st.chat_message("assistant"):
        st.write(reply)