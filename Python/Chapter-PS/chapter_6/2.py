subject1=int(input("enter the subject mark 1:"))
subject2=int(input("enter the subject mark 2:"))
subject3=int(input("enter the subject mark 2:"))

total_percentage=(100*(subject1+subject2+subject3))/300

if (total_percentage>=40 and subject1>=33 and subject2>=33 and subject3>=33 ):
     print("you are passs")

else:
     print("you are fail!")     

