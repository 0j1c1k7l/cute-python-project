print("=" * 50)
print("        SYSTEM BOOTING...")
print("=" * 50)

name = input("Enter your name: ")

print("\nScanning user...")
print("Loading profile...")
print("Checking personality...")
print("Checking smile...")
print("Checking cuteness level...")

if name.lower() == "crush":
    print("\nResult: TOO CUTE TO HANDLE")
else:
    print("\nResult: Suspiciously adorable")

print("\nAccessing hidden database...")
password = input("Enter password to continue: ")

if password.lower() == "iloveyou":
    print("\nPassword accepted.")
else:
    print("\nWrong password.")
    print("Hint: it's what I'm too shy to say.")
    
    password2 = input("\nTry again: ")

    if password2.lower() == "iloveyou":
        print("\nCorrect.")
    else:
        print("\nStill wrong...")
        print("Fine, I'll just let you in anyway.")

print("\nConnecting to emotional server...")
print("Connection established.")

print("""
Choose an option:

[1] View friendship status
[2] View secret message
[3] Open heart folder
[4] Exit
""")

choice = input("Select option: ")

if choice == "1":
    print("\nFriendship Status: Best person ever")

elif choice == "2":
    print("\nDecrypting message...")
    print("3%")
    print("17%")
    print("42%")
    print("76%")
    print("100%")
    
    print("""
SECRET MESSAGE:
Out of everyone I talk to,
you're honestly the one
I wait for the most.
""")

elif choice == "3":

    print("\nOpening folder...")
    
    print("""
heart_folder/
├── memories.txt
├── random_thoughts.txt
├── screenshots/
├── favorite_person.exe
└── hidden_confession.txt
""")

    open_file = input("\nOpen hidden_confession.txt? [Y/N]: ")

    if open_file.lower() == "y":

        print("\nDecrypting confession...\n")

        print("""
Sometimes I act normal,
but honestly?

I get happy from the smallest things:
your messages,
your jokes,
even just seeing your name online.

It's kinda embarrassing,
but you became someone important to me.
""")

        print("\nSystem warning:")
        print("User may be developing feelings.")

    else:
        print("\nFile closed.")
        print("Coward mode activated.")

elif choice == "4":
    print("\nLogging out...")
    print("Wait.")
    
    last = input("Before you go... do you like me? [Y/N]: ")

    if last.lower() == "y":
        print("\nMISSION SUCCESS ❤️")
    else:
        print("\nThat's okay.")
        print("I'll still think you're special.")

else:
    print("\nUnknown option.")
    print("But you're still my favorite bug in the system.")

print("\n" + "=" * 50)
print("        PROGRAM TERMINATED")
print("=" * 50)
