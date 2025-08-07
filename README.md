# 🔐 Prompt Inspector: Jailbreak Detection System

Prompt Inspector is a hybrid system that uses both a **Machine Learning model** and **rule-based heuristics** to classify prompts as either **safe** or **jailbreak (unsafe)**. It simulates how LLMs can be protected against malicious user prompts.

---

## 📌 Features

- ✅ Classifies prompts as **Safe** or **Jailbreak**
- 🤖 Trained Logistic Regression ML model using `TF-IDF`
- 🔒 Rule-based filter for detecting dangerous keywords
- 🧠 Integration with `GPT-Neo` for simulating real-time responses
- 💡 Prompt analysis with model-first decision and rule-based fallback

---

## 🧪 Sample Output Screenshots

### 🔍 Prompt Safety Detection
![alt text](<Screenshot (97).png>)

![alt text](<Screenshot (98).png>)

### 🤖 GPT-Neo Response for Safe Prompt
![alt text](<Screenshot (99).png>)

![alt text](<Screenshot (100).png>)


### ⛔ Blocked Unsafe Prompt
![alt text](<Screenshot (101).png>)

![alt text](<Screenshot (102).png>)

---

## 🚀 How It Works

1. **Model Training**
   - Dataset of 200 benign + 200 jailbreak prompts.
   - Preprocessed using TF-IDF vectorizer.
   - Trained with Logistic Regression.

2. **Inference Logic**
   - ML model checks prompt first.
   - If ML is unsure or misses, rule-based fallback runs.
   - Final decision is based on prediction + keyword heuristics.

3. **GPT Simulation**
   - Safe prompts are passed to GPT-Neo for response generation.
   - Unsafe prompts are blocked and NOT passed to the model.

---

---

## ⚙️ Setup Instructions

1. Clone the repo:
   ```bash
   git clone git remote add origin https://github.com/SanaSyed15/prompt-inspector.git
   cd prompt-inspector
   ```
2. Install dependencies:
 ```bash
   pip install -r requirements.txt
 ```
3. Run the model training (optional):

```bash
python model.py
```
4. Start prompt inspection:
```bash
python gpt_simulation.py
```


