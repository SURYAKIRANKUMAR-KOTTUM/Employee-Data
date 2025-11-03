import pickle


def viewemployee():
    empno=int(input("Enter Employee Number To view Other Details:"))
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
            if(record[0]==empno):
                found=True
                rec=record
                break
        print("-"*50)
        if(found):
            print(f"\tEmployee Number:{rec[0]}")
            print(f"\tEmployee Number:{rec[1]}")
            print(f"\tEmployee Number:{rec[2]}")
        else:
            print("\tEmployee Number Does Not exits")
        print("-"*50)
def viewallemplpoyee():
    try:
        print("-"*50)
        print("\tEno\t\tName\tSal")
        print("-"*50)
        with open("employee.pick","rb") as fp:
            while(True):
                try:
                    record=pickle.load(fp)
                    for val in record:
                        print(f"\t{val}",end="\t")
                    print()
                except EOFError:
                    print("-"*50)
                    break
    except FileNotFoundError:
        print("File Does Not Exite")