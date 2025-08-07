import os.path


def read_write(inputfile, outputfile):
    try:
        if not os.path.exists(inputfile):
            print(f"file named {inputfile} doesn't exist")
            return
    except:
        print(f"An error has oocured")

    with open(inputfile, 'r') as file: inputfile_content = file.read()
    input_content_modified = inputfile_content.upper()
    with open(outputfile, 'w') as outfile: outfile.write(input_content_modified)
    print(f"operation successfully")


if __name__== "__main__":
    input_file = "original.txt"
    output_file = "outfile.txt"

    # put content in the original file
    try:
        content = """
            hi my name is gbandi wake!
            I'm student in software engineering 
            I'm interrest in Embedded sytem.
        """
        with open(input_file, 'w') as file: file.write(content)
    except:
        print(f"An error has oocured")

    read_write(inputfile=input_file, outputfile=output_file)


