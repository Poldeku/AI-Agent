import os, sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_functions import available_functions, call_function

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    args = sys.argv[1:]
    verbose = "--verbose" in args

    if len(args) < 1:
        print("Please provide a message for the agent")
        print("\nExample message: What if Shrek was not kill?")
        return sys.exit(1)
    
    clean_args = filter(lambda a: a != "--verbose", args)
    prompt = " ".join(clean_args)
    messages = [
        types.Content(role="user", parts=[types.Part(text=prompt)])
    ]
    iterator = 0

    while iterator < 20:
        try:
            iterator += 1
            response = client.models.generate_content(
                model="gemini-2.0-flash-001",
                contents=messages,
                config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt)
                )
            prompt_tokens = response.usage_metadata.prompt_token_count
            response_tokens = response.usage_metadata.candidates_token_count

            if verbose:
                print(f"User prompt: {prompt}")
                print(f"Prompt tokens: {prompt_tokens}")
                print(f"Response tokens: {response_tokens}")

            if not response.function_calls:
                if response.text:
                    print("Here is the response:")
                    print(response.text)
                break
            
            function_response = []
            for function_call_part in response.function_calls:
                function_call_result = call_function(function_call_part, verbose=verbose)
                if not function_call_result.parts[0].function_response.response:
                    raise Exception("Fatal error.")
                else:
                    function_response.append(function_call_result.parts[0])
                    if verbose:
                        print(f"-> {function_call_result.parts[0].function_response.response}")
            function_calls = types.Content(role="user", parts=function_response)
            messages.append(function_calls)

            for candidate in response.candidates:
                messages.append(candidate.content)
            
        except Exception as e:
            print(f"Error: Could not generate a response {e}")

if __name__ == "__main__":
    main()
