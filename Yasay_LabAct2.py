FILE_NAME = "Record.txt"

def get_next_id():
    try:
        with open(FILE_NAME, "r") as f:
            lines = f.readlines()
            if not lines:
                return 1
            ids = [int(line.split(",", 1)[0]) for line in lines if line.strip()]
            return max(ids) + 1 if ids else 1
    except FileNotFoundError:
        return 1
    
def Create():
    with open(FILE_NAME, "a") as f:
        tid = get_next_id()
        name = input("Enter Name: ")
        Age = input("Enter Age: ")
        DoB = input("Enter Date of birth: ")
        Add = input("Enter Address: ")
        record = f"{tid},{name},{Age},{DoB},{Add}\n"
        f.write(record)
        print(f"Transaction added{tid}.")

def View():
    try:
        with open(FILE_NAME, "r") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print("No Records found.")
        return

    if not lines:
        print("No Records found.")
        return

    print("\nID | Name       | Age     | Birth   | Address")
    print("-"*60)
    for line in lines:
        tid, name, Age, DoB, Add = line.strip().split(",", 4)
        print(f"{tid:2} | {name:10} | {Age:8} | {DoB:8} | {Add:15}")

def main():
    while True:
        print ("""\n==== Records Tabs ====
     [1] Enter Personal Information
     [2] View Records
     [3] Exit\n""")
        choice = input("Select a number to start: ")

        if choice == "1":
            Create()
        elif choice == "2":
            View()
        elif choice == "3":
            print("Closing...... thank you for using Romlabs Systems ;>")
            break
        else:
            print("Invalid Option pls try again ;>")
if __name__ == "__main__":
    main()
