# from google import genai

# client = genai.Client(api_key="AQ.Ab8RN6Jq8WeDNfNmx5MUusi7NNnIulZN-EMVXamB5Den9gzAEQ")

# chat = client.chats.create(
#     model="gemini-2.0-flash",
#     config={
#         "system_instruction": "You are a smart AI assistant named Cosmic, like Alexa."
#     }
# )

# while True:
#     user_input = input("You: ")

#     if user_input.lower() in ["exit", "quit"]:
#         break

#     response = chat.send_message(user_input)

#     print("Cosmic:", response.text)




import requests

# 🔑 Your Hugging Face API key
HF_API_KEY = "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"

API_URL = "https://api-inference.huggingface.co/models/google/flan-t5-large"


headers = {
    "Authorization": f"Bearer {HF_API_KEY}"
}

# 🧠 System instruction (like Gemini config)
SYSTEM_PROMPT = "You are a smart AI assistant named Cosmic, like Alexa."

# 📜 Store conversation history
chat_history = []

def query_huggingface(user_input):
    global chat_history

    # Build conversation context
    conversation = SYSTEM_PROMPT + "\n\n"

    for turn in chat_history:
        conversation += f"You: {turn['user']}\nCosmic: {turn['bot']}\n"

    conversation += f"You: {user_input}\nCosmic:"

    payload = {
        "inputs": conversation,
        "parameters": {
            "max_new_tokens": 100,
            "temperature": 0.7
        }
    }

    response = requests.post(API_URL, headers=headers, json=payload)

    if response.status_code != 200:
        return f"Error: {response.text}"

    data = response.json()

    try:
        reply = data[0]["generated_text"]
    except:
        reply = str(data)

    # Save to history
    chat_history.append({
        "user": user_input,
        "bot": reply
    })

    return reply


# 🔁 Chat loop (same as your original)
while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit"]:
        break

    response = query_huggingface(user_input)

    print("Cosmic:", response)