import pickle


def addemployee():
    with open("employee.pick","ab") as fp:
        try:
            print("-"*50)
            empno=int(input("Enter Employee number:"))
            empname=input("Enter Employee Name:")
            empsal=float(input("Enter Employee Salary"))
            print("-"*50)
            lst=list()
            lst.append(empno)
            lst.append(empname)
            lst.append(empsal)
            pickle.dump(lst,fp)
            print("\t Employee Record Saved in File Sucessfully")
            print("-"*50)
        except ValueError:
            print("\tDont Enter Alnums,Stars,Symbols For Empno,Salary")
            