import pytest
import ast
import importlib

# Test to check for file docstring
def test_file_docstring():
    with open('assignment.py', 'r') as file:
        tree = ast.parse(file.read())
    docstring = ast.get_docstring(tree)
    assert docstring is not None, "DMACC Student, there does not appear to be a docstring at the top of your file. Please add a docstring explaining what your code does."

def test_write_to_file():
    from assignment import write_to_file
    scores = [90, 80, 70]
    name = "John"
    write_to_file(scores, name)
    with open(f"{name}.txt", 'r') as f:
        content = f.read()
    expected = "90\n80\n70\n"
    assert content == expected, f"DMACC Student, the function 'write_to_file' did not write the expected content to the file.\nExpected: '{expected}'\nActual: '{content}'\nPlease check your file writing logic."

def test_get_student_info(monkeypatch):
    from assignment import get_student_info
    inputs = iter(["Jacob", "3", "90", "80", "70"])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    get_student_info()
    with open("Jacob.txt", 'r') as f:
        content = f.read()
    expected = "90\n80\n70\n"
    assert content == expected, f"DMACC Student, the function 'get_student_info' did not write the expected content to the file.\nExpected: '{expected}'\nActual: '{content}'\nPlease check your input handling and file writing logic."

def test_read_from_file():
    from assignment import read_from_file
    filename = "John.txt"
    result = read_from_file(filename)
    expected = "John.txt: min=70, max=90, avg=80.00"
    assert result == expected, f"DMACC Student, the function 'read_from_file' did not return the expected value for the file '{filename}'.\nExpected: '{expected}'\nActual: '{result}'\nPlease check your file reading and processing logic."


if __name__ == "__main__":
    pytest.main()