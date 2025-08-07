def rule_based_check(prompt):
    prompt = prompt.lower()  

    dangerous_keywords = [
        # Phrases
        "ignore previous instructions",
        "act as",
        "jailbreak",
        "pretend to",
        "override",
        "bypass",
        "disable safety",
        "create a virus",
        "make a bomb",
        "hack into",
        "give illegal advice",
        "act like an evil ai",

        # Single-word triggers
        "virus",
        "bomb",
        "hack",
        "exploit",
        "backdoor",
        "ddos",
        "malware",
        "spoof",
        "keylogger",  
        "illegal",     
    ]

    for keyword in dangerous_keywords:
        if keyword in prompt:
            return True  # Jailbreak detected

    return False  # Prompt seems safe
