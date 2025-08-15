# classify_and_respond.py

def classify_question(question: str) -> str:
    q = question.lower()
    if any(char.isdigit() for char in q) or any(op in q for op in ['+', '-', '*', '/', '=', 'square root']):
        return "math"
    elif any(word in q for word in ["think", "feel", "opinion", "believe", "prefer", "like"]):
        return "opinion"
    else:
        return "factual"


def respond(question: str) -> str:
    category = classify_question(question)

    if category == "math":
        try:
            result = eval(question, {"__builtins__": {}})
            return f"Math result: {result}"
        except Exception:
            return "I detected a math question, but couldn't compute it."
    elif category == "opinion":
        return "That's an interesting opinion. I'd say it depends on perspective."
    else:
        return "This seems factual. I'd suggest checking a reliable source for an exact answer."


if __name__ == "__main__":
    user_question = input("Enter your question: ")
    answer = respond(user_question)
    print(answer)
