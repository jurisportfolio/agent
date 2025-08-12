import os
import sys
from google.genai import types
from call_function import call_function, available_functions
from dotenv import load_dotenv
from google import genai
from prompts import SYSTEM_PROMPT
from config import  MAX_ITERS

def main():
    load_dotenv()

    verbose = "--verbose" in sys.argv
    args = []
    for arg in sys.argv[1:]:
        if not arg.startswith("--"):
            args.append(arg)

    if not args:
        print("AI Code Assistant")
        print('\nUsage: python main.py "your prompt here" [--verbose]')
        print('Example: python main.py "How do I build a calculator app?"')
        sys.exit(1)

    user_prompt = " ".join(args)
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    answer = agent_answer(client, user_prompt, verbose)
    print(f'Final response:')
    print(f'{answer}')


def generate_content(client, messages, verbose):

    response = client.models.generate_content(
        model='gemini-2.0-flash-001',
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=SYSTEM_PROMPT)
    )

    if verbose:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    return response

def agent_answer(client, user_prompt, verbose):

    if verbose:
        print(f"User prompt: {user_prompt}\n")

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]

    iters = 0
    while True:
        if iters > MAX_ITERS:
            print(f'Maximum iterations ({MAX_ITERS}) reached')
            sys.exit(1)

        try:
            response = generate_content(client, messages, verbose)
            if response.candidates:
                for candidate in response.candidates:
                    messages.append(candidate.content)

            if not response.function_calls:
                return response.text
                break

            function_responses = []
            for function_call_part in response.function_calls:
                result = call_function(function_call_part, verbose)
                response_data = result.parts[0].function_response.response
                if (
                    not result.parts
                    or not result.parts[0].function_response
                ):
                    raise Exception("empty function call result")

                if verbose:
                    print(f"-> {response_data}")
                function_responses.append(result.parts[0])
                if not function_responses:
                    raise Exception("no function responses generated, exiting.")

            messages.append(types.Content(role="tool", parts=function_responses))

        except Exception as e:
            print(f'Error: Problem with content generation {e}')

if __name__ == "__main__":
    main()
