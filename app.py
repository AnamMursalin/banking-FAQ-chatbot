import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

# 1. Setup the API Key
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# 2. The Mock Tool
# IMPORTANT: Gemini uses the "Docstring" below to understand the function.
def get_account_balance(account_name: str):
    """
    Get the current bank balance for a specific user.
    
    Args:
        account_name: The full name of the customer, e.g., Anam
    """
    database = {"anam": 1500.75, "shariq": 2800.00}
    balance = database.get(account_name.lower())
    return {"balance": balance} if balance else {"error": "Account not found"}

# 3. Initialize the Model with Tools
# We pass the actual function directly into the 'tools' list.
# Change from 'gemini-1.5-flash' to 'gemini-2.5-flash'
model = genai.GenerativeModel(
    model_name='gemini-2.5-flash', 
    tools=[get_account_balance]
)

# 4. The Execution Logic (Automatic Function Calling)
def ask_chatbot(user_input):
    # 'enable_automatic_function_calling' handles the loop for you!
    chat = model.start_chat(enable_automatic_function_calling=True)
    
    response = chat.send_message(user_input)
    
    # Check if a tool was used in the history of this chat
    tool_used = any(
        'function_call' in str(part) 
        for content in chat.history 
        for part in content.parts
    )
    
    return response.text, tool_used

# Quick Test
if __name__ == "__main__":
    print(ask_chatbot("How much money does Anam have?"))