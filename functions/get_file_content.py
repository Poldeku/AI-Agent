import os
from config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
    current_path = os.path.join(working_directory, file_path)
    target_file = os.path.abspath(current_path)
    if not target_file.startswith(os.path.abspath(working_directory)):
        return f"Error: Cannot read '{file_path}' as it is outside the permitted working directory"
    if not os.path.isfile(current_path):
        return f"Error: File not found or is not a regular file: '{file_path}'"
    try:
        with open(current_path, "r") as f:
            content = f.read(MAX_CHARS + 1)
            if len(content) < MAX_CHARS:
                return content
            return content + f"[...File '{file_path}' truncated at {MAX_CHARS} characters]"
    except Exception as e:
        return f"Error reading file {e}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the content of the file in the provided file path or file name constrained by working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The directory to open the file from, relative to the working directory. If not provided, open the file in the working directory itself",
            ),
        },
    ),
)
    