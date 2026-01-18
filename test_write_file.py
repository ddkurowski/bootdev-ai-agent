from functions.write_file import write_file

def test():
    current_result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print(f'Current result of lorem.txt is: {current_result}')

    pkg_result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print(f'Current result of "pkg/morelorem.txt" is: {pkg_result}')

    tmp_result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    print(f'Currnet result of "/tmp/temp.txt" is: {tmp_result}')

if __name__ == "__main__":
    test()