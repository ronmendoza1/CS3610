from Final_Exam import FileReader

def FileReader(filename):
    with open(filename, 'r') as file:
        data = file.read()
    return data

def main():
    filename = input("Enter the filename to read: ")
    data = FileReader(filename)
    print(data)