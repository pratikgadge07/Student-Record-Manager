FILE_NAME = "STUDENT.TXT"

while True:
    print()
    print("STUDENT RECORD MANAGER")
    print()
    print("1. ADD STUDENT")
    print("2. VIEW STUDENT")
    print("3. SEARCH STUDENT")
    print("4. EXIT")
    print()

    choice = int(input("Enter your choice :"))

    if choice == 1:
        sid = int(input("Enter student id :"))
        name = input("Enter student name :")
        marks = int(input("Enter student marks :"))

        with open(FILE_NAME,"a") as f:
            f.write(f"{sid},{name},{marks},")
        
        print("Record Added successfully......")

    elif choice == 2:

        try:
            with open(FILE_NAME, "r") as f:
                data = f.read()

                if data:
                    print("Student Records :")
                    print(data)
                else:
                    print("No Records found")
        except FileNotFoundError:
            print("File does not exist")
    
    elif choice == 3:
        search_id = int(input("Search student Id :"))
        try:
            with open(FILE_NAME, "r") as f:
                data = f.read()
                if not data:
                    print("No records found")

                else:
                    records = data.split(",")

                    found = False

                    for i in range(0, len(records)-1, 3):
                        sid = int(records[i])
                        name = records[i+1]
                        marks = records[i+2]

                        if sid == search_id:
                            print("\nStudent Found")
                            print("ID    :", sid)
                            print("Name  :", name)
                            print("Marks :", marks)
                            found = True
                            break

                    if not found:
                        print("Student record not found")

        except FileNotFoundError:
            print("File does not exist")
        
        
    elif choice ==4:
        print("Program are closed....")
        break

    else:
        print("Invalid Choice....")