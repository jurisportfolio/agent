from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file


# def test4():
#     for file, new_content in zip(["main.py", "pkg/calculator.py", "/bin/cat", "pkg/does_not_exist.py"],
#                     ["wait, this isn't lorem ipsum", "lorem ipsum dolor sit amet", "this should not be allowed"]):
#         result = run_python_file("calculator", file, new_content)
#         print(f"Result for {file}:")
#         print(result)
#         print("")

def test5():
    file = [ "main.py",  "main.py", "tests.py",  "../main.py",  "nonexistent.py"]
    result = run_python_file("calculator", file[0])
    print(f"Result for {file[0]}:")
    print(result)
    print("")

    result = run_python_file("calculator", file[1], ["3 + 5"])
    print(f"Result for {file[1]}:")
    print(result)
    print("")

    result = run_python_file("calculator", file[2])
    print(f"Result for {file[2]}:")
    print(result)
    print("")

    result = run_python_file("calculator", file[3])
    print(f"Result for {file[3]}:")
    print(result)
    print("")

    result = run_python_file("calculator", file[4])
    print(f"Result for {file[4]}:")
    print(result)
    print("")

if __name__ == "__main__":
    test5()
