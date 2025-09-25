# python
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content

def main():
    """result = get_files_info("calculator", ".")
    print("Result for current directory:")
    print(result)
    print("")

    result = get_files_info("calculator", "pkg")
    print("Result for 'pkg' directory:")
    print(result)

    result = get_files_info("calculator", "/bin")
    print("Result for '/bin' directory:")
    print(result)

    result = get_files_info("calculator", "../")
    print("Result for '../' directory:")
    print(result)
    """
    result = get_file_content("calculator", "main.py")
    print(result)

    result = get_file_content("calculator", "pkg/calculator.py")
    print(result)

    result = get_file_content("calculator", "/bin/cat")
    print(result)

if __name__ == "__main__":
    main()

"""
from functions.get_file_content import get_file_content

def show(label, result):
    print(f"{label}:")
    print(result[:200])  # preview
    print("---")

def main():
    print("tests starting")
    show("main.py", get_file_content("calculator", "main.py"))
    show("pkg/calculator.py", get_file_content("calculator", "pkg/calculator.py"))
    show("/bin/cat", get_file_content("calculator", "/bin/cat"))
    show("missing", get_file_content("calculator", "pkg/does_not_exist.py"))
    show("lorem", get_file_content("calculator", "lorem.txt"))

if __name__ == "__main__":
    main()
"""
