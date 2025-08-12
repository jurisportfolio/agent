import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes the given string content to a file located within a permitted working directory. Creates any missing parent directories as needed. Returns a success message or an error if the operation fails or if the path is outside the allowed directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Relative path to the target file (from the working directory). Can include subdirectories. Must remain within the permitted working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The text content to write to the specified file. Existing file content will be overwritten."
            )
        },
    ),
)

def write_file(working_dir, file_path, content):
    abs_working_dir = os.path.abspath(working_dir)
    abs_full_path = os.path.abspath(os.path.join(working_dir, file_path))

    if not abs_full_path.startswith(abs_working_dir):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if os.path.exists(abs_full_path) and os.path.isdir(abs_full_path):
        return f'Error: "{file_path}" is a directory, not a file'
    try:
        os.makedirs(os.path.dirname(abs_full_path), exist_ok=True)

        with open(abs_full_path, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: writing to file: {e}'
