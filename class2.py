student_firstname = input("enter your first name:")
student_surname = input("what is your surname?")
student_age = input("enter your age")
student_department = input("what is your department")
accounting_score = int(input("what is your accounting score? "))
bookkeeping_score = int(input("what is your bookkeeping score? "))
economics_score = int(input("what is your economics score? "))


total_score = accounting_score + bookkeeping_score + economics_score

average_score = total_score / 3


print("student name:", student_firstname, student_surname)
print("student age:", student_age)
print("student department:", student_department)
print("accounting score:", accounting_score)
print("bookkeeping score:", bookkeeping_score)
print("economics score:", economics_score)
print("total score:", total_score)
print("average score:", average_score)
print(f"student name: {student_firstname} {student_surname} has an average score of {average_score}")