import os
from google.genai import types
from .config import MAX_CONTENT_CHARACTERS


def get_file_content(working_directory, file_path):
    try:
        candidate_path = os.path.join(working_directory, file_path)
        if not os.path.abspath(candidate_path).startswith(
            os.path.abspath(working_directory)
        ):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(candidate_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(candidate_path, "r") as f:
            file_contents = f.read(MAX_CONTENT_CHARACTERS)
            larger_contents = f.read(MAX_CONTENT_CHARACTERS + 1)

        if len(larger_contents) > len(file_contents):
            # file_contents = file_contents[:MAX_CONTENT_CHARACTERS]
            file_contents += f'[...File "{file_path}" truncated at {MAX_CONTENT_CHARACTERS} characters]'

        return file_contents
    except Exception as e:
        return f"Error: {e}"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="returns the contents of a named file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file to read, relative to the working directory. If not provdied, will cause an error.",
            ),
        },
    ),
)

if __name__ == "__main__":
    print(get_file_content("calculator", "main.py"))
    print(get_file_content("calculator", "lorem.txt"))
    print(get_file_content("calculator", "../"))
    print(get_file_content("calculator", "/bin"))
