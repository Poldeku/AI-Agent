import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    current_path = os.path.join(working_directory, directory)
    if not os.path.abspath(current_path).startswith(os.path.abspath(working_directory)):
        return f"Error: Cannot list '{directory}' as it is outside the permitted working directory"
    if not os.path.isdir(current_path):
        return f"Error: '{directory}' is not a directory"
    path_contents = os.listdir(current_path)
    try:
        result = []
        for item in path_contents:
            item_path = os.path.join(current_path, item)
            size = os.path.getsize(item_path)
            isdir = os.path.isdir(item_path)
            result.append(f"- {item}: file_size={size} bytes, is_dir={isdir}")
        return "\n".join(result)
    except Exception as e:
        return f"Error listing files {e}"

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