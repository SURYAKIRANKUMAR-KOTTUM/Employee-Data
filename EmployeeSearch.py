import pickle
def searchemployee():
    empno=int(input("Enter Employee Number to View Other Details:"))
    records=[]
    with open("employee.pick","rb") as fp:
        while(True):
            try:
                record=pickle.load(fp)
                records.append(record)
            except EOFError:
                break
        found=False
        for record in records:
            if(record [0]==empno):
                found=True
                break
        print("-"*50)
        if (found):
            print("\tEmployee Exits In Company")
        else:
            print("\tInvalid Employee-- Does  not Exits")
        print("-"*50)