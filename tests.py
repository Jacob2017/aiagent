import unittest
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python import run_python_file


class TestRunPython(unittest.TestCase):
    def setup(self):
        pass

    def test_no_args(self):
        result = run_python_file("calculator", "main.py")
        print(result)
        self.assertTrue("STDOUT" in result)
        self.assertTrue("Usage" in result)

    def test_basic(self):
        result = run_python_file("calculator", "main.py", ["3 + 5"])
        print(result)
        self.assertTrue("STDOUT" in result)
        self.assertTrue("8" in result)

    def test_tests(self):
        result = run_python_file("calculator", "tests.py")
        print(result)
        self.assertTrue("STDOUT" in result)
        self.assertTrue("Ran 9 tests in" in result)

    def test_error(self):
        result = run_python_file("calculator", "../main.py")
        print(result)
        self.assertTrue('Cannot execute "../main.py" as it is outside' in result)

    def test_nonexistent(self):
        result = run_python_file("calculator", "nonexistent.py")
        print(result)
        self.assertTrue('File "nonexistent.py" not found' in result)


# class TestWriteFile(unittest.TestCase):
#     def setup(self):
#         pass

#     def test_lorem(self):
#         result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
#         print(result)
#         self.assertTrue("28 characters written" in result)

#     def test_more_lorem(self):
#         result = write_file(
#             "calaculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"
#         )
#         print(result)
#         self.assertTrue("26 characters written" in result)

#     def test_error(self):
#         result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
#         print(result)
#         self.assertTrue("Error:" in result)


# class TestFileContent(unittest.TestCase):
#     def setup(self):
#         pass

#     def test_main(self):
#         result = get_file_content("calculator", "main.py")
#         print(result)
#         self.assertTrue("def main():" in result)

#     def test_calc(self):
#         result = get_file_content("calculator", "pkg/calculator.py")
#         print(result)
#         self.assertTrue("def _apply_operator(self, operators, values)" in result)

#     def test_bin(self):
#         result = get_file_content("calculator", "/bin/cat")
#         print(result)
#         self.assertTrue(
#             'Error: Cannot read "/bin/cat" as it is outside the permitted working directory'
#             in result
#         )

#     def test_not_exist(self):
#         result = get_file_content("calculator", "pkg/does_not_exist.py")
#         print(result)
#         self.assertTrue("Error:" in result)


# class TestFileInfo(unittest.TestCase):
#     def setup(self):
#         pass

#     def test_current(self):
#         result = get_files_info("calculator", ".")
#         print(result)
#         self.assertTrue("Result for current directory:" in result)
#         self.assertTrue("- main.py" in result)
#         self.assertTrue("- pkg" in result)
#         self.assertTrue("is_dir=False" in result)
#         self.assertTrue("is_dir=True" in result)
#         self.assertTrue("bytes" in result)

#     def test_pkg(self):
#         result = get_files_info("calculator", "pkg")
#         print(result)
#         self.assertTrue("Result for pkg directory:" in result)
#         self.assertTrue("- calculator.py" in result)
#         self.assertTrue("- render.py" in result)
#         self.assertTrue("is_dir=False" in result)

#     def test_parent(self):
#         result = get_files_info("calculator", "../")
#         print(result)
#         self.assertEqual(
#             result,
#             'Error: Cannot list "../" as it is outside the permitted working directory',
#         )

#     def test_bin(self):
#         result = get_files_info("calculator", "/bin")
#         print(result)
#         self.assertEqual(
#             result,
#             'Error: Cannot list "/bin" as it is outside the permitted working directory',
#         )


if __name__ == "__main__":
    unittest.main()
