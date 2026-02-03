import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
import config
from call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key is None:
    raise Exception('No API key provided, please check your .env file')

client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="BootDev AI Agent")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

response = client.models.generate_content(
    model='gemini-2.5-flash', 
    contents=messages,
    config=types.GenerateContentConfig(tools=[available_functions],
    system_instruction=system_prompt,
    temperature = 0),
    )

if response.usage_metadata is None:
    raise RuntimeError('API request failed, please try again')

function_call_result = []

if response.function_calls is None:
    pass
else:
    for call in response.function_calls:
        result = call_function(call, verbose=args.verbose)
        if len(result.parts) == 0:
            raise Exception('result.parts cannot be empty')
        if result.parts[0].function_response is None:
            raise Exception('No function response found.')
        if result.parts[0].function_response.response is None:
            raise Exception('No result returned')
        function_call_result.append(result.parts[0])

# def print_response(response):
#     if response.function_calls is None:
#         print(response.text)
#     else:
#         for call in response.function_calls:
#             result = call_function(call, verbose=args.verbose)
#             if len(result.parts) == 0:
#                 raise Exception('types.Content cannot be empty')
#             if result.parts[0].function_response is None:
#                 raise Exception('No function response found.')
#             if result.parts[0].function_response.response is None:
#                 raise Exception('No result returned')
#             function_call_result.append(result.parts[0])


if args.verbose is True:
    print(f'User prompt: {args.user_prompt}')
    print(f'Prompt tokens: {response.usage_metadata.prompt_token_count}')
    print(f'Response tokens: {response.usage_metadata.candidates_token_count}')
    if len(function_call_result) > 0:
        for call in function_call_result:
            print(f"-> {call.function_response.response['result']}")
else:
    print(response.text)