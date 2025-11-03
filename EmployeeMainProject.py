from EmpMenu import menu
from EmployeeAdd import addemployee
from EmployeeDelete import deleteemployee
from EmployeeUpdate import updateemployee
from EmployeeView import viewemployee,viewallemplpoyee
from EmployeeSearch import searchemployee
while(True):
    try:
        menu()
        ch=int(input("Enter Ur Choice:"))
        match(ch):
            case 1:
                addemployee()
            case 2:
                deleteemployee()
            case 3:
                updateemployee()
            case 4:
                viewemployee()
            case 5:
                viewallemplpoyee()
            case 6:
                searchemployee()
            case 7:
                print("\tThx for Using Project")
                break
            case _:
                print("\tUr selection of Operation is Wrong--Try Again")
    except ValueError:
        print("\tDon't Enter Alnums,Strs And Symbols for Choice----Try again")