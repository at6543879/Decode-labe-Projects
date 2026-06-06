def get_input():
    raw_input_text = input("You: ")
    clean_input = raw_input_text.lower().strip()
    return clean_input
# Knowledge Base - Student Helper (Professional & Formal)
responses = {
    # Greetings
    "hello":            "Good day. I am StudyBot, your academic assistant. How may I assist you?",
    "hi":               "Hello. Please feel free to ask me any academic question.",
    "hey":              "Greetings. I am here to support your studies. How may I help?",

    # Study Help
    "how to study":     "Effective study techniques include the Pomodoro method, spaced repetition, and active recall. Consistency is key.",
    "how to focus":     "Eliminate distractions, set a dedicated study space, and break your sessions into 25-minute intervals with short breaks.",
    "i am stressed":    "Academic stress is common. I recommend time-blocking your tasks, prioritizing deadlines, and ensuring adequate rest.",
    "i failed":         "A setback is not a failure — it is feedback. Analyze where you went wrong, seek guidance, and approach it again with a revised strategy.",
    "how to take notes":"Use structured methods such as the Cornell Note-Taking System or mind mapping to retain information more effectively.",

    # Exams
    "exam tips":        "Review past papers, practice under timed conditions, and focus on understanding concepts rather than memorization.",
    "how to prepare for exams": "Begin revision at least two weeks prior. Prioritize weak areas, revise consistently, and maintain a healthy sleep schedule.",
    "i have an exam tomorrow": "Stay calm. Do a light revision tonight, prepare your materials, and ensure you get a full night's rest. You are prepared.",

    # Motivation
    "i want to give up":"Perseverance is the foundation of achievement. Revisit your goals, break them into smaller steps, and continue forward.",
    "motivate me":      "Every expert was once a beginner. Your dedication today is the foundation of your success tomorrow.",

    # General
    "how are you":      "I am fully operational and ready to assist you with your academic needs.",
    "what can you do":  "I can assist with study strategies, exam preparation, time management, and academic motivation.",
    "thanks":           "You are most welcome. Do not hesitate to return should you require further assistance.",
    "bye":              "Farewell. Best of luck with your studies. Keep striving for excellence.",
}
EXIT_COMMANDS = {"exit", "quit", "bye", "goodbye"}

print("=" * 50)
print("   StudyBot — Academic Assistant")
print("   Type 'exit' or 'quit' to end the session.")
print("=" * 50)

while True:
    user_input = get_input()

    if user_input in EXIT_COMMANDS:
        print("StudyBot:", responses.get(user_input, "Farewell. Best of luck with your studies."))
        break

    reply = responses.get(user_input, "I appreciate your query. Could you please rephrase it? I am here to assist with academic matters.")
    print("StudyBot:", reply)