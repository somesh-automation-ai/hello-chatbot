"""
Hello Chatbot: A simple Groq API chatbot
Purpose: Use Groq's fast LLM to respond to user questions
"""

from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

"""
lines 6 to 12
"Groq" = a library (toolkit) for talking to Groq's AI
"os" and "dotenv" = tools for reading your .env file (where you saved your API key)
load_dotenv() = "Go read the .env file"
client = Groq(...) = "Create a connection to Groq using my API key"

Think of it like: You're getting your phone and opening WhatsApp to message a friend.
"""

def chat_with_groq(user_question):
    """
    Takes a user question, sends it to Groq, returns the response.
    
    Args:
        user_question (str): What the user is asking
    
    Returns:
        str: Groq's response
    """
    try:
        # Call Groq API with user question. Lines 36 to 42 is API call
        message = client.chat.completions.create(
            model="llama-3.3-70b-versatile",  # Fast Groq model (free tier)
            messages=[
                {"role": "user", "content": user_question}
            ],
            max_tokens=1024,
        )
        """
        client.chat.completions.create(...) - This is calling the API client (likely Groq or OpenAI‑style) 
        to generate a chat completion. In plain terms: it sends a request to the AI model and asks it to 
        produce a response.

        model="mixtral-8x7b-32768" - Specifies which AI model to use. Mixtral‑8x7B is a large language model.
        The 32768 part indicates the maximum context window (number of tokens the model can handle in one go).

        messages=[{"role": "user", "content": user_question}]  
        This is the conversation input.
        Chat models expect a list of messages, each with a role (user, assistant, or system) and content.
        Here, only one message is passed: the user’s question (user_question variable).
        Example: if user_question = "What is caching in system design?", the model sees that as the user’s input.

        max_tokens=1024  
        This limits the length of the model’s response. A token is roughly 4 characters of English text.
        So 1024 tokens ≈ 700–800 words. This prevents the model from generating excessively long answers.

        message = ...  
        The result of the API call (the model’s response) is stored in the variable message.

        You can later access message.choices[0].message.content (depending on the client library) to get the 
        actual text reply.

        ⚡ Analogy
        Think of this like ordering food at a restaurant:

        Model = which chef you want (Mixtral‑8x7B).

        Messages = the order you give (your question).

        Max tokens = portion size limit (no more than 1024 words).

        Message variable = the plate of food you get back (the AI’s answer).
        """
        
        # Extract the text response
        response_text = message.choices[0].message.content
        """
        The API returns a structured response object.
        message.choices[0] → gets the first generated answer.
        .message.content → extracts the actual text reply from the model.
        """
        return response_text
    
    except Exception as e:
        return f"Error: {str(e)}"


def main():
    """Main chatbot loop."""
        #Lines 95 to 98 are introductory prints
    print("=" * 60)
    print("🤖 Welcome to Hello Chatbot (Powered by Groq)!")
    print("Ask me anything. Type 'exit' to quit.")
    print("=" * 60)
    

    while True: #Starts a loop that keeps running until the user decides to quit.
        # Get user input
        user_input = input("\n📝 You: ").strip() # .strip() removes extra spaces before/after the input.
        
        # Check if user wants to exit. 
        # If the user types "exit" (case-insensitive), the chatbot says goodbye and breaks out of the loop.
        if user_input.lower() == "exit":
            print("\n👋 Goodbye!")
            break
        
        # Skip empty input
        # If the user presses Enter without typing anything, it asks them to provide input and restarts the loop.
        if not user_input:
            print("(Please ask something)")
            continue
        
        # Call Groq and print response
        print("\n🤖 Groq: ", end="")
        response = chat_with_groq(user_input)
        print(response)


if __name__ == "__main__":
    main()

"""
Think of this as a friendly receptionist:

Greets you with a welcome banner.

Waits for your question.

If you say “exit,” they politely say goodbye.

If you stay silent, they nudge you to ask something.

Otherwise, they pass your question to Groq (the expert) and relay the answer back.
"""