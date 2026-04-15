me_con=input("Does the student have a medical cause (Y/N): ").strip().upper()

if me_con=="Y":
    print("The student is eligible for special consideration.")
else:
    attendance=int(input("Enter the attendance percentage: "))

    if attendance >= 75:
        print("Allowed.")
    else:
        print("Not allowed.")