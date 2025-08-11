import os
from google.genai import types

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

def get_files_info(working_directory, directory="."):

   abs_working_dir = os.path.abspath(working_directory)
   abs_full_path = os.path.abspath(os.path.join(working_directory, directory))

   if not abs_full_path.startswith(abs_working_dir):
       return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

   if not os.path.isdir(abs_full_path):
       return f'Error: "{directory}" is not a directory'

   try:
      files = []
      for filename in os.listdir(abs_full_path):
         filepath = os.path.join(abs_full_path, filename)
         file_size = 0
         is_dir = os.path.isdir(filepath)
         file_size = os.path.getsize(filepath)
         files.append(
            f'- {filename}: file_size={file_size} bytes, is_dir={is_dir}'
         )

      return '\n'.join(files)
   except Exception as e:
      return f'Error listing files: {e}'

def main():
   result = get_files_info("calculator", ".")
   print(result)

if __name__ == "__main__":
   main()
