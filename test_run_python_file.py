from functions.run_python_file import run_python_file

def test():
    main_py_test = run_python_file("calculator", "main.py")
    print(f'Running main.py test: {main_py_test}')

    calculator_test = run_python_file("calculator", "main.py", ["3 + 5"])
    print(f'Running calculator test: {calculator_test}')

    tests_py_test = run_python_file("calculator", "tests.py")
    print(f'Running tests.py test: {tests_py_test}')

    parent_dir_test = run_python_file("calculator", "../main.py")
    print(f'Running parent dir test: {parent_dir_test}')

    nonexistent_test = run_python_file("calculator", "nonexistent.py")
    print(f'Running nonexsistent.py test: {nonexistent_test}')

    lorem_test = run_python_file("calculator", "lorem.txt")
    print(f'Running lorem.txt test: {lorem_test}')

if __name__ == "__main__":
    test()