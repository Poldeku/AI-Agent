import os, subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    current_path = os.path.join(working_directory, file_path)
    target_file = os.path.abspath(current_path)
    if not target_file.startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(target_file):
        return f'Error: File "{file_path}" not found.'
    if not target_file.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    try:
        result = subprocess.run(["python3", target_file, *args], capture_output=True, cwd=os.path.abspath(working_directory), timeout=30, text=True)
        parts = []
        if result.stdout:
            parts.append(f"STDOUT:\n{result.stdout}")
        if result.stderr:
            parts.append(f"STDERR:\n{result.stderr}")
        if result.returncode != 0:
            parts.append(f"Process exited with code\n{result.returncode}")
        if not parts:
            return "No output produced."
        return "\n".join(parts)
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file with provided arguments, arguments are optional. Constrained by the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The directory to run the file from, relative to the working directory. If not provided, run file in the working directory itself.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="The arguments to pass to the function, if not provided ignore the args.",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="A single argument string passed to the Python file"
                )
            )
        },
    ),
)    