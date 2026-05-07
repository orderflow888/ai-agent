import os
from dotenv import load_dotenv 
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt
from functions.call_function import available_functions
from functions.get_files_info import schema_get_files_info



#def main():
   # print("Hello from agent!")

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key == None:
    raise RuntimeError('Not found')


client = genai.Client(api_key=api_key)
parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
parser.add_argument("user_prompt", type=str, help="User prompt")

args = parser.parse_args()

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

response = client.models.generate_content(
    model='gemini-2.5-flash', contents=messages,
    config=types.GenerateContentConfig(
    tools=[available_functions], system_instruction=system_prompt)
)
if not response.usage_metadata:
    raise RuntimeError("Gemini API response appears to be malformed")

prompt_tokens = response.usage_metadata.prompt_token_count
response_tokens = response.usage_metadata.candidates_token_count

if args.verbose:
    print(f'''User prompt: {args.user_prompt}
    Prompt tokens: {prompt_tokens}
    Response tokens: {response_tokens}''')
    
if response.function_calls:
    for function_call in response.function_calls:
        print(f"Calling function: {function_call.name}({function_call.args})")
else:
    print(response.text)

#if __name__ == "__main__":
 #   main()
