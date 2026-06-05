💪 Fit For You AI Coach

# =========================================
# Project Description
# =========================================

Fit For You AI Coach is a beginner-friendly AI fitness chatbot that generates personalized workout plans and remembers user progress over time using chat memory. It is designed for beginners who want structured, adaptive fitness guidance without needing a personal trainer.

# =========================================
# Problem Statement
# =========================================

Many beginners struggle with knowing what workouts to do and how to progress safely. Most fitness apps are static and do not adapt based on user feedback or experience. This application solves that by using AI to generate structured workout plans that adapt using stored conversation memory.

# =========================================
# Technology Stack
# =========================================

- Python
- Streamlit (UI framework)
- SQLite (local database for memory storage)
- Groq API (LLaMA 3.1 model for AI responses)
- python-dotenv (environment variable management)

# =========================================
# How to set up
# =========================================

1. Clone the repository

git clone https://github.com/19029489/Fit_For_You_AI_Coach.git
cd <your-project-folder>

2. Create Virtual Environment (Ways varies in terms of different terminals)

python -m venv venv
venv\Scripts\activate

3. Install dependencies

pip install -r requirements.txt

4. Create .env file

GROQ_API_KEY=your_api_key_here

5. Run the application

streamlit run app.py

# =========================================
# Usage Examples
# =========================================

-----------
 Example 1
-----------

User Input:
“I want to lose weight and I'm a beginner, no health issues and I can exercise 3 days a week”

Output:
As a beginner, we'll start with gentle exercises that can be done without equipment. Since you have 3 workout days, we'll focus on one day at a time.

Day 1: Bodyweight Circuit

Warm-up (5 minutes)

Jumping jacks: 30 seconds
Dynamic stretching: leg swings, arm circles, and torso twists
Main Exercises (3 sets of 8-12 reps each, 30 seconds rest between sets)

Squats
Push-ups (modified on knees if needed)
Lunges (per leg)
Plank (hold for 30-60 seconds)
Bicycle crunches (per side)
Cool-down (5 minutes)

Static stretching: focus on legs, chest, and back
Progression Tip

As you get more comfortable with the exercises, aim to increase the number of repetitions or sets.
How did this workout day feel? Was it too easy, too hard, or just right?

-----------
 Example 2
-----------

User Input:
“This workout was too tough”

Output:
Adjusting for Progress

Since the workout was too tough, we'll make some adjustments to make it more manageable.

Day 2: Bodyweight Circuit (Easier Version)

Warm-up (5 minutes)

Jumping jacks: 30 seconds
Dynamic stretching: leg swings, arm circles, and torso twists
Main Exercises (3 sets of 6-10 reps each, 30 seconds rest between sets)

Bodyweight squats (lower yourself halfway)
Modified push-ups (knees on ground)
Walking lunges (instead of stationary)
Wall plank (hold for 20-30 seconds)
Knee lifts (instead of bicycle crunches)
Cool-down (5 minutes)

Static stretching: focus on legs, chest, and back
Progression Tip

As you get more comfortable with the exercises, aim to increase the number of repetitions or sets.
How do you feel about this revised workout day?

# =========================================
# Known Limitation
# =========================================

- Memory is keyword-based, so it may miss context if phrasing is different

- No true structured fitness tracking (e.g., weights, reps history tracking is limited)

- Since chat history is remembered by name, if two people have the same name, they would be sharing the same chat history

# =========================================
# Future Improvements
# =========================================

- Add structured fitness tracking (sets, reps, and workout progression history) to enable measurable user progress tracking over time.

- Improve AI personalization by making workout generation adapt based on stored user performance and feedback history, rather than only recent chat context.

