import csv
def read_dictionary(filename, key_column_index):
    s_dictionary = {}
    with open (filename,"rt" ) as csvfile:
        csvreader = csv.reader(csvfile, delimiter = ",")
        next(csvreader)
        for row in csvreader:
            key_value = row[key_column_index]
            s_dictionary[key_value]=row
    return s_dictionary



def main():
    Key_index = 0
    Name_index = 1
    student = read_dictionary("students.csv", Key_index)
    inumber = input("Please enter an I-Number: ")
    inumber = inumber.replace("-", "")
    if not inumber.isdigit():
        print("Invalid I-Number")
    elif len(inumber) != 9:
        print("An I-Number must be 9 digits long") 
    elif len(inumber) >= 9:
        print("An I-Number must not exceed 9 digits")
    else:
        if inumber in student:

            student = student[inumber]
            name = student[Name_index]
            print(f"The student name is {name}")
        else:
            print("No such student!")


if __name__ == "__main__":
    main()