import os
from dotenv import load_dotenv
from openai import OpenAI

# 1. LOAD_DOTENV: Reads the .env file and injects variables into the environment.
# This prevents hardcoding sensitive API keys directly into your source code.
load_dotenv()

# 2. INITIALIZE CLIENT: Creates a connection instance to OpenAI.
# By default, it looks for an environment variable named 'OPENAI_API_KEY'.
client = OpenAI()

# 3. CONVERSATION STATE: A list used to manage "Short-Term Memory".
# - 'role': 'system' sets the behavior/rules for the AI.
# - 'content': The actual text instructions the AI must follow.
messages = [
    {"role": "system", "content": "You are a helpful and concise AI assistant."}
]

print("--- CLI Chatbot Started (Type 'exit' to quit) ---")

# 4. MAIN LOOP: Keeps the application alive for a continuous back-and-forth conversation.
while True:
    try:
        # A. INPUT: Pauses the program to wait for the user to type a message.
        user_input = input("\nYou: ")

        # B. EXIT LOGIC: Safely breaks the 'while' loop if keywords are typed.
        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        # C. PACKING HISTORY: Append the new user message to the 'messages' list.
        # This builds the 'context' that will be sent to the AI in the next step.
        messages.append({"role": "user", "content": user_input})

        # D. API INFERENCE: Sends the current conversation history to the model.
        # In 2026, 'gpt-3.5-turbo' is often replaced by 'gpt-4o-mini' for better speed.
        completion = client.chat.completions.create(
            model="gpt-3.5-turbo", 
            messages=messages
        )

        # E. EXTRACTION: Drills down into the response object.
        # .choices[0] picks the first generated answer; .message.content gets the text.
        ai_response = completion.choices[0].message.content

        # F. OUTPUT: Displays the AI's generated response to the terminal.
        print(f"AI: {ai_response}")

        # G. STATE PERSISTENCE: IMPORTANT! We must add the AI's response back to the list.
        # This allows the AI to "remember" what it previously said in the next turn.
        messages.append({"role": "assistant", "content": ai_response})

    except Exception as e:
        # EXCEPTION HANDLING: Prevents the bot from crashing on network or API errors.
        print(f"\n[Error]: {e}")
