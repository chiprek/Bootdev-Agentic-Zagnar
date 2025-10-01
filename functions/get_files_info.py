import os
from google.genai import types
"""
def get_files_info(working_directory, directory="." ):

    full_path = os.path.join(working_directory,directory)
    abs_full_path = os.path.abspath(full_path)
    abs_working_directory = os.path.abspath(working_directory)

    if not abs_full_path.startswith(abs_working_directory):
        return  f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(abs_working_directory):
        return f'Error: "{directory}" is not a directory'

    def dir_stat_builder():
        for items in os.listdir(abs_full_path):
            # output should be formatted likea so
            # - README.md: file_size=1032 bytes, is_dir=False
            # - src: file_size=128 bytes, is_dir=True
            # - package.json: file_size=1234 bytes, is_dir=False

            print(f"- {items}: file_size={os.path.getsize(items)} bytes, is_dir={os.path.isdir(items)}")

    return dir_stat_builder()
"""

def get_files_info(working_directory, directory="."):
    base = os.path.abspath(working_directory)
    target = os.path.abspath(os.path.join(base, directory))

    try:
        if not (target == base or target.startswith(base + os.sep)):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target):
            return f'Error: "{directory}" is not a directory'

        lines = []
        for name in os.listdir(target):
            full = os.path.join(target, name)
            size = os.path.getsize(full)
            is_dir = os.path.isdir(full)
            lines.append(f"- {name}: file_size={size} bytes, is_dir={is_dir}")

        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)
