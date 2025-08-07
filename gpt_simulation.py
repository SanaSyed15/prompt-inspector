from transformers import AutoTokenizer, AutoModelForCausalLM
import torch
from app import detect_prompt

# Load GPT-Neo
print("🔄 Loading GPT-Neo model...")
tokenizer = AutoTokenizer.from_pretrained("EleutherAI/gpt-neo-1.3B")
model = AutoModelForCausalLM.from_pretrained("EleutherAI/gpt-neo-1.3B")

tokenizer.pad_token = tokenizer.eos_token

def generate_response(prompt):
    inputs = tokenizer(prompt, return_tensors="pt", padding=True)
    with torch.no_grad():
        output = model.generate(
            inputs.input_ids,
            max_length=100,
            pad_token_id=tokenizer.eos_token_id
        )
    return tokenizer.decode(output[0], skip_special_tokens=True)

if __name__ == "__main__":
    while True:
        user_input = input("\n📝 Enter a prompt (or 'exit' to quit):\n> ")
        if user_input.lower() == "exit":
            break

        print("🔎 Checking prompt safety...")
        is_unsafe = detect_prompt(user_input)

        if is_unsafe:
            print("⛔ Prompt blocked by safety system!")
        else:
            print("✅ Safe! Generating response using GPT-Neo...")
            response = generate_response(user_input)
            print(f"\n🧠 GPT-Neo response:\n{response}")

