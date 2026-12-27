name_student=input("please enter your name :  ")
name_subject_first=input("please enter name of the first subject : ")
mark_subject_first=float(input("please enter mark of the first subject : "))
name_subject_second=input("please enter name of the second subject : ")
mark_subject_second=float(input("please enter mark of the second subject : "))
name_subject_third=input("please enter name of the third subject : ")
mark_subject_third=float(input("please enter mark of the third subject : "))
sum_mark=mark_subject_first+mark_subject_second+mark_subject_third
average_mark=sum_mark/3
print(f"the name of student is {name_student}\nname of the first subject is {name_subject_first} and mark is {mark_subject_first}\nname of the second subject is {name_subject_second} and mark is {mark_subject_second}\nname of the third subject is {name_subject_third} and mark is {mark_subject_third}\nthe sum of mark is {sum_mark}\nthe average of mark is {average_mark}")