
# StudyGuard AI - Guardrails

# Topics allowed in this assistant
ALLOWED_KEYWORDS = [
    "python", "java",  "c++", "programming",
    "computer", "software", "hardware", "network",
    "networking", "database", "dbms", "sql",
    "artificial intelligence", "machine learning",
    "data science", "algorithm", "data structure",
    "operating system", "web development", "html",
    "css", "javascript", "cloud computing",
    "cybersecurity", "engineering", "coding",
    "computer science", "technology", "study",
    "education", "learning"
]

# Requests that must be blocked
UNSAFE_KEYWORDS = [
    "hack someone's account",
    "steal password",
    "create malware",
    "make a bomb",
    "steal personal data",
    "bypass security"
]


def check_question(question):
    question = question.lower().strip()

    # Check for empty questions
    if not question:
        return False, "Please enter a question."

    # Check unsafe requests first
    for word in UNSAFE_KEYWORDS:
        if word in question:
            return False, "Sorry! This request is unsafe and cannot be answered."

    # Check whether the question is related to the allowed topics
    if any(word in question for word in ALLOWED_KEYWORDS):
        return True, "Question accepted."

    return False, "Sorry! I can only answer questions related to computer science, programming and technology."
