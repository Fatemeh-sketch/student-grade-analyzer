students = [
    {"name": "Anna" , "grade": 18},
    {"name" : "Sara" , "grade": 14},
    {"name" : "Emily" , "grade" : 9}
]

def add_student():
    while True:
        name = input("Enter student name:")
        if name.isalpha():
            break
        print("Please enter a valid name.")
    while True:
        try:
            grade = int(input("Enter student grade: "))

            if 0 <= grade <= 20 :
                break

            print("Grade must be between 0 and 20.")
        except ValueError:
            print ("Please enter a valid grade.")

    students.append({"name": name, "grade" : grade})

def show_report():
    total = 0
    print("Student Grade Report")
    print("--------------------")
    for student in students :
        name = student["name"]
        grade = student["grade"]
        if grade >= 10 :
            status = "Passed"
        else:
            status = "Failed"
        print(name + ":" , grade , "-" , status)
        total = total + grade
        
    average = total / len(students)
    print()
    print("Average:" , round(average , 2))
        
    highest = max (student["grade"]for student in students)
    print("Highest:" , highest)
    lowest = min (student["grade"]for student in students)
    print("Lowest:" , lowest)

    print("Top students:")
    for student in students:
        if student["grade"]== highest:
            print("-", student ["name"])
    print("Lowest students:")
    for student in students:
        if student ["grade"] == lowest:
            print("-" , student["name"])

while True :
    add_student()
    answer = input("Add another student?")
    if answer == "no" :
        break
show_report()
