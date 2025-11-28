import os
from google.genai import types

def write_file(working_directory, file_path, content):
    current_path = os.path.join(working_directory, file_path)
    target_file = os.path.abspath(current_path)
    if not target_file.startswith(os.path.abspath(working_directory)):
        return f"Error: Cannot write to '{file_path}' as it is outside the permitted working directory"
    try:
        if os.path.exists(target_file) and os.path.isdir(target_file):
            return f"Error: Unable to write a file, '{file_path}' is a directory not a file"
        if not os.path.exists(target_file):
            os.makedirs(os.path.dirname(target_file), exist_ok=True)
            with open(target_file, "w") as f:
                f.write(content)
            return f"Successfully wrote to '{file_path}' ({len(content)} characters written)"
        else:
            with open(target_file, "w") as f:
                f.write(content)
            return f"Successfully wrote to '{file_path}' ({len(content)} characters written)"
    except Exception as e:
        return f"Error: Failed to write file {e}"
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes or overwrites content of the file in provided directory constrained to the working directory. Creates the file if it does not exist.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The directory to write content to a file to, relative to the working directory. If not provided write a file in the working directory itself",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content that has to be written to the file. If not provided ignore the content."
            )
        },
    ),
)            