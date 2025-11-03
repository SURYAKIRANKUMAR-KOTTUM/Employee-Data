import pickle
def deleteemployee():
    empno=int(input("Enter Employee Number to Delete:"))
    records=[]
    with open("employee.pick","rb") as fp:
        while(True):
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
    if (found):
        records.pop(index)
        print("\tEmployee Record Deleted")
        with open("employee.pick","wb") as fp:
            for record in records:
                pickle.dump(record,fp)
    else:
        print("\t Employee Record Does Not Exits")