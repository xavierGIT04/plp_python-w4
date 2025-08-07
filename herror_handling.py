import os.path


def ask_filename():
    filename = input("Enter the filename : ")
    return filename

def write_file(inputfile):
    try:
        if not os.path.exists(inputfile):
            print(f"this file {inputfile} doesn't exist")
        else:
            with open(inputfile, 'r') as file: content = file.read()
            print(content)
    except:
        print(f"An error has occured")

if __name__ == "__main__":
    write_file(ask_filename())