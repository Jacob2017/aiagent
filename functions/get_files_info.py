import os

# from google import genai
from google.genai import types
# from pathlib import Path


def get_files_info(working_directory, directory="."):
    candidate_path = os.path.join(working_directory, directory)
    if not os.path.abspath(candidate_path).startswith(
        os.path.abspath(working_directory)
    ):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(candidate_path):
        return f'Error: "{directory}" is not a directory'

    result_str = ""

    result_str += (
        f"Result for {'current' if directory == '.' else directory} directory:\n"
    )
    for path in os.listdir(candidate_path):
        joined_path = os.path.join(candidate_path, path)
        result_str += f"- {path}: file_size={os.path.getsize(joined_path)} bytes, is_dir={os.path.isdir(joined_path)}\n"

    result_str += "\n"
    return result_str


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


if __name__ == "__main__":
    print(get_files_info("calculator", "."))
    print(get_files_info("calculator", "pkg"))
    print(get_files_info("calculator", "../"))
    print(get_files_info("calculator", "/bin"))
