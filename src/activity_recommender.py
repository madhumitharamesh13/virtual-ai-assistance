import random

ACTIVITIES = {
    "learning": [
        "Learn a new Python concept.",
        "Explore an interesting machine learning topic.",
        "Read a technical article.",
        "Practice a programming problem."
    ],

    "entertainment": [
        "Play a fun number guessing game.",
        "Explore an interesting science fact.",
        "Try a fun general knowledge quiz."
    ],

    "productivity": [
        "Create a task list for today.",
        "Organize your pending tasks.",
        "Set three achievable goals for today."
    ],

    "creativity": [
        "Write a short creative story.",
        "Explore a new project idea.",
        "Try brainstorming innovative solutions."
    ],

    "health": [
        "Take a short break.",
        "Go for a refreshing walk.",
        "Try a simple relaxation activity."
    ]
}

def recommend_activity(category = None):
    if category is None:
        category = random.choice(list(ACTIVITIES.keys()))

    category = category.lower().strip()

    if category not in ACTIVITIES:
        return ("Sorry, I don't have recommendations for that category yet.") 

    activity = random.choice(ACTIVITIES[category])

    return f"Recommended activity: {activity}"

def get_available_categories():
    return list(ACTIVITIES.keys())

def get_all_recommendations():
    return ACTIVITIES.copy()