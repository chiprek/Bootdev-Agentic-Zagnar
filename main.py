import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types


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
        print('\nExample: python main.py "How do I get attention from the opposite sex?"\n')
        sys.exit(1)

    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    user_prompt = " ".join(args)

    if verbose_response:
        print(f"User prompt: {user_prompt}\n")

    messages = [
            types.Content(role="user", parts=[types.Part(text=user_prompt)]),
        ]

    generate_content(client,messages,verbose_response)



def generate_content(client, messages, verbose_response):

    response = client.models.generate_content(
        model='gemini-2.0-flash-001',
        contents=messages,
    )
    if verbose_response:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    print(f"Response:\n {response.text}")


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
