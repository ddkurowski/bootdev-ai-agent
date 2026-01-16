from functions.get_file_content import get_file_content

def test():

    current_result = get_file_content("calculator", "main.py")
    print("Result for main.py")
    print(f'{current_result}\n')

    calculator_result = get_file_content("calculator", "pkg/calculator.py")
    print('Result for "pkg/calculator.py"')
    print(f'{calculator_result}\n')

    cat_result = get_file_content("calculator", "/bin/cat")
    print('result for "/bin/cat"')
    print(f'{cat_result}\n')

    missing_result = get_file_content("calculator", "pkg/does_not_exist.py")
    print('result for "pkg/does_not_exist.py"')
    print(f'{missing_result}\n')


if __name__ == "__main__":
    test()