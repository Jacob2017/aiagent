import os
import subprocess
from google.genai import types


def run_python_file(working_directory: str, file_path: str, args=[]):
    full_path = os.path.join(working_directory, file_path)
    if not os.path.abspath(full_path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(full_path):
        return f'Error: File "{file_path}" not found.'
    if not file_path.endswith(".py"):
        return f'"{file_path}" is not a Python file.'

    completed_process = subprocess.run(
        ["uv", "run", full_path, *args],
        capture_output=True,
        # args=args,
        timeout=30,
        cwd=".",
    )
    output_str = ""
    if len(completed_process.stdout) == 0 and len(completed_process.stderr) == 0:
        output_str += "No output produced."
    else:
        output_str = f"STDOUT: {str(completed_process.stdout)}\nSTDERR:{str(completed_process.stderr)}"
    if completed_process.returncode != 0:
        output_str += f"\nProcess exited with code {completed_process.returncode}"
    return output_str


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a python file at the given file path, constrained to the working directory, with any command line arguments provided.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The python file path to run, relative to the working directory. If not provided or not ending in '.py', it will cause an error.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional arugment to add any arguments to the python file execution. If not provided, no arguments will be passed.",
                items=types.Schema(
                    type=types.Type.STRING,
                ),
            ),
        },
    ),
)


if __name__ == "__main__":
    print(run_python_file("calculator", "main.py"))
    print(run_python_file("calculator", "main.py", ["3 + 5"]))
    print(run_python_file("calculator", "tests.py"))
