import os
import subprocess

def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_dir]
        if args:
            command.extend(args)
        run_command = subprocess.run(command, cwd=working_directory, capture_output=True,
        text=True, timeout=30)
        parts = []
        if run_command.stdout:
            parts.append(f"STDOUT: {run_command.stdout}")
        if run_command.stderr:
            parts.append(f"STDERR: {run_command.stderr}")
        if run_command.returncode != 0:
            parts.append(f"Process exited with code {run_command.returncode}")
        return "\n".join(parts) if parts else "No output produced"

    
    except Exception as e:
        return f"Error: executing Python file: {e}"
