
filename = input("Enter the name of the file: ")

try:
    
    with open(filename, 'r') as file:
        content = file.read()
        print("\nFile content:\n")
        print(content)
    
except FileNotFoundError:
    print('the file you want to read does not exist')


