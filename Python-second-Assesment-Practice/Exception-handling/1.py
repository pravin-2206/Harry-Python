try:
    marks = int(input("Enter marks:"))

    if marks < 0 or marks > 100:
        raise ValueError("Marks must be between 0 and 100")

    print("Your marks:", marks)

except ValueError:
    print("Entered number is wrong!")

finally:
    print("Congratulations! Program executed.")
    


       