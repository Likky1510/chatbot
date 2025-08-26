# chatbot
It gives the answers based on the user prompts
import google.generativeai as genai

# Configure Gemini
genai.configure(api_key="API_KEY_HERE")

# Pick model
model = genai.GenerativeModel("gemini-1.5-flash")

# Chat history
chat = model.start_chat(history=[])

print("🤖 Carrier Craft Chatbot is ready! Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Carrier Craft: Goodbye 👋")
        break

    response = chat.send_message(user_input)
    print("Carrier Craft:", response.text)
