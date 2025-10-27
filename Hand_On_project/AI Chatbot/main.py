import os
import random
from openai import OpenAI

# Load API key from environment variable
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    print("❌ ERROR: Missing API key. Set it with:")
    print('setx OPENAI_API_KEY "your_api_key_here"')
    exit(1)

# OpenAI client
client = OpenAI(api_key=api_key)

# Conversation history
messages = []

# Smart mock fallback
def mock_response(user_input):
    user_input_lower = user_input.lower()
    
    greetings = ["hi", "hello", "hey", "good morning", "good evening"]
    farewells = ["bye", "exit", "goodbye", "see you"]
    
    if any(word in user_input_lower for word in greetings):
        return random.choice([
            "Hello Meherab! How are you today?",
            "Hey Meherab! Nice to chat with you.",
            "Hi Meherab! What would you like to talk about?"
        ])
    elif "elon musk" in user_input_lower:
        return "Elon Musk is a tech entrepreneur, CEO of SpaceX and Tesla."
    elif any(word in user_input_lower for word in farewells):
        return "Goodbye Meherab! Have a great day! 👋"
    elif "your name" in user_input_lower:
        return "I am Elena, your AI assistant."
    else:
        return random.choice([
            "Interesting! Tell me more.",
            "I see… what else?",
            "Hmm, I’d like to know more about that.",
            "Can you explain that in a bit more detail?"
        ])

# Completion function with API + fallback
def completion(user_input):
    global messages
    messages.append({"role": "user", "content": user_input})
    
    try:
        # Call OpenAI API
        chat_completion = client.chat.completions.create(
            model="gpt-4o",
            messages=messages
        )
        response = chat_completion.choices[0].message.content
        messages.append({"role": "assistant", "content": response})
        print(f"Elena: {response}\n")
    except Exception as e:
        print(f"⚠️ Elena: API unavailable. Using local response. Reason: {e}\n")
        # Fallback to smart local response
        response = mock_response(user_input)
        messages.append({"role": "assistant", "content": response})
        print(f"Elena: {response}\n")

# Main chat loop
if __name__ == "__main__":
    print("Elena: Hi Meherab, I am Elena — your AI assistant! Type 'exit' to quit.\n")
    while True:
        user_input = input("Meherab: ").strip()
        if user_input.lower() == "exit":
            print("Elena: Goodbye Meherab! 👋")
            break
        completion(user_input)
