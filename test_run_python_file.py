# test_run_python_file.py

from functions.run_python_file import run_python_file

print("1. main.py (no args):")
print(run_python_file("calculator", "main.py"))
print("")

print("2. main.py (3 + 5):")
print(run_python_file("calculator", "main.py", ["3 + 5"]))
print("")

print("3. tests.py:")
print(run_python_file("calculator", "tests.py"))
print("")

print("4. ../main.py:")
print(run_python_file("calculator", "../main.py"))
print("")

print("5. nonexistent.py:")
print(run_python_file("calculator", "nonexistent.py"))
print("")

print("6. lorem.txt:")
print(run_python_file("calculator", "lorem.txt"))
