import pickle


def updateemployee():
    empno=int(input("Enteer Employee Number to Update salary:"))
    records=[]
    with open("employee.pick","rb") as fp:
        while (True):
            try:
                record=pickle.load(fp)
                records.append(record)
            except EOFError:
                break
    found=False
    for recindex in range(len(records)):
        if (records[recindex][0]==empno):
            index=recindex
            found=True
            break
    if(found):
        newsal=float(input("Enter New Employee salary:"))
        records[index][2]=newsal
        with open("employee.pick","wb") as  fp:
            for record in records:
                pickle.dump(record,fp)
                print("\tEmployee Salary Updated--Verify")
    else:
        print("\tEmployee number Does Not Exits")
