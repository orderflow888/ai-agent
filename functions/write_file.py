import os
from google import genai
from google.genai import types

def write_file(working_directory, file_path, content):
    try: 
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_dir):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        dir_name = os.path.dirname(target_dir)
        if dir_name:
            os.makedirs(dir_name, exist_ok=True)

        with open(target_dir, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        
    except Exception as e:
        return f"Error: {e}"    
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="creates or overwrites a file using provided text",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["content", 'file_path'],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="name or path of the file to create or overwrite",
            ),
            'content': types.Schema(
                 type=types.Type.STRING,
                 description="text to write into the file",
            ),
        },
    ),
)