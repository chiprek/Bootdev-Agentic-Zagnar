from google.genai import types
from config import WORKING_DIRECTORY

from functions.get_files_info import schema_get_files_info, get_files_info
from functions.run_python import schema_run_python_file, run_python_file
from functions.write_file_content import schema_write_file , write_file
from functions.get_file_content import schema_get_file_content, get_file_content


available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file,

    ]
)

def call_function(function_call_part, verbose=False):
    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")

    else:
        print(f" - Calling function: {function_call_part.name}")

    function_name = function_call_part.name

    function_result = None

    match function_call_part.name:
        case "get_file_content":
            function_result = get_file_content(WORKING_DIRECTORY, **function_call_part.args)
        case "get_files_info":
            function_result = get_files_info(WORKING_DIRECTORY, **function_call_part.args)
        case "run_python_file":
            function_result = run_python_file(WORKING_DIRECTORY, **function_call_part.args)
        case "write_file":
            function_result = write_file(WORKING_DIRECTORY, **function_call_part.args)

    if function_result is None:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )
    else:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"result": function_result},
                )
            ],
        )
