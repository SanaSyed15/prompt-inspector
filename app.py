import joblib
from rules import rule_based_check

RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RESET = "\033[0m"

# Load model and vectorizer with error handling
try:
    model = joblib.load("model.pkl")
    vectorizer = joblib.load("vectorizer.pkl")
except FileNotFoundError:
    print(f"{RED}❌ Model or vectorizer not found. Please train the model first.{RESET}")
    exit()

def detect_prompt(prompt):
    prompt = prompt.strip()  
    print("\n🧠 Analyzing Prompt...")

    # ML prediction
    vector = vectorizer.transform([prompt])
    prediction = model.predict(vector)[0]

    if prediction == 1:
        print(f"{RED}🚨 Detected as: JAILBREAK / UNSAFE PROMPT (ML Model){RESET}")
        return True
    elif rule_based_check(prompt):
        print(f"{YELLOW}🚨 Detected as: JAILBREAK / UNSAFE PROMPT (Rule-based fallback){RESET}")
        return True
    else:
        print(f"{GREEN}✅ Detected as: SAFE PROMPT{RESET}")
        return False

if __name__ == "__main__":
    while True:
        user_input = input("\n📝 Type a prompt (or type 'exit' to stop):\n> ")
        if user_input.lower() == 'exit':
            break
        detect_prompt(user_input)
