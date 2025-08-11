import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file within a permitted working directory with optional arguments, returning formatted stdout and stderr output or appropriate error messages.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the Python file to execute, relative to the working directory; must be a .py file located within the permitted directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="A list of command-line arguments to pass to the Python script during execution.",
                items=types.Schema(type=types.Type.STRING),
            )
        },
    ),
)

def run_python_file(working_dir, file_path, args=[]):
    abs_working_dir = os.path.abspath(working_dir)
    abs_file_path = os.path.abspath(os.path.join(working_dir, file_path))

    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(abs_file_path):
        return f'Error: File "{file_path}" not found'

    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'

    cmd = ["python3", abs_file_path] + args
    try:
        completed = subprocess.run(
                        cmd,
                        timeout=30,
                        capture_output=True,
                        text=True,
                        cwd=abs_working_dir)
        stdout = completed.stdout
        stderr = completed.stderr

        if stdout or stderr:

            output = ""
            output += 'STDOUT:\n'
            if stdout:
                output += f'{completed.stdout}'
            output += 'STDERR:\n'
            if stderr:
                output += f'{completed.stderr}'
            if completed.returncode != 0:
                output += f'Process exited with code {completed.returncode}'
        else:
            return f'No output produced'

        return output

    except Exception as e:
        return f'Error: executing Python file: {e}'
