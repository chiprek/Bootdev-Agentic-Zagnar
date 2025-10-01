from tabnanny import verbose
from call_function import available_functions, call_function
import os
import sys
from config import MAX_ITERS
from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import system_prompt

def main():
    load_dotenv()

    verbose_response = "--verbose" in sys.argv
    args = []

    for arg in sys.argv[1:]:
        if not arg.startswith("--"):
            args.append(arg)

    if not args:
        print_title()
        print("\nNo arguments were passed.")
        print('\nUsage: python main.py "Your prompt here in quotes"[--verbose]')
        print('Example: python main.py "How do I fix the calculator?"')
        sys.exit(1)

    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    user_prompt = " ".join(args)

    if verbose_response:
        print(f"User prompt: {user_prompt}\n")

    messages = [
            types.Content(role="user", parts=[types.Part(text=user_prompt)]),
        ]

    #generate_content(client,messages,verbose_response)

    iters = 0
    while True:
        iters += 1
        if iters > MAX_ITERS:
            print(f"Maximum interations ({MAX_ITERS}) has bean reached")
            sys.exit(1)

        try:
            final_response = generate_content(client, messages, verbose)
            if final_response:
                print("Final response:")
                print(final_response)
                break
        except Exception as e:
            print(f"Error in generate content: {e}")

def generate_content(client, messages, verbose_response):

    response = client.models.generate_content(
        model='gemini-2.0-flash-001',
        contents=messages,
        config =types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
        ),
    )
    if verbose_response:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    if response.candidates:
        for candidate in response.candidates:
            function_call_content = candidate.content
            messages.append(function_call_content)

    if not response.function_calls:
        return response.text

    function_responses = []
    for function_call_part in response.function_calls:
        function_call_result = call_function(function_call_part, verbose_response)
        if not function_call_result.parts or not function_call_result.parts[0].function_response:
            raise Exception("Empty function call result")
        if verbose_response:
            print(f"-> {function_call_result.parts[0].function_response.response}")
        function_responses.append(function_call_result.parts[0])

    if not function_responses:
        raise Exception("no function responses generated, exiting.")

    messages.append(types.Content(role="tool", parts=function_responses))



    #print(f"Response:\n {response.text}")


def print_title():
    print()
    print("        {_       {__         {__                  {__                     {_                                 {__                       {__  ")
    print("       {_ __     {__      {__   {__               {__                    {_ __                    {_         {__                       {__  ")
    print("      {_  {__    {__     {__          {__         {__   {__             {_  {__     {____  {____     {____ {_{_ {_   {__    {__ {__  {_{_ {_")
    print("     {__   {__   {__     {__        {__  {__  {__ {__ {_   {__         {__   {__   {__    {__    {__{__      {__   {__  {__  {__  {__  {__  ")
    print("    {______ {__  {__     {__       {__    {__{_   {__{_____ {__       {______ {__    {___   {___ {__  {___   {__  {__   {__  {__  {__  {__  ")
    print("   {__       {__ {__      {__   {__ {__  {__ {_   {__{_              {__       {__     {__    {__{__    {__  {__  {__   {__  {__  {__  {__  ")
    print("  {__         {__{__        {____     {__     {__ {__  {____        {__         {__{__ {__{__ {__{__{__ {__   {__   {__ {___{___  {__   {__ ")


if __name__ == "__main__":
    main()
