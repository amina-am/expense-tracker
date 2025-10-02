def Add():
    print("Add Expense")
    Cat=input("Enter the Category:")
    Exp=float(input("Enter Expense:"))
    Date=input("Enter Date:")
    f=open("Expenses.txt","a")
    f.write(f"{Cat} {Exp} {Date}")
    f.write("\n")
    f.close()

def View():
    print("View Expense")
    f=open("Expenses.txt","r")
    print("Category  ||  Expense  ||  Date")
    for line in f:
        y=line.split()
        print(f"{y[0]} || {y[1]} || {y[2]}")
    f.close()

def Cal():
    f=open("Expenses.txt","r")
    total=0
    for line in f:
        y=line.split()
        total+=float(y[1])
    print("Total Expenses: ",total)
    f.close()

while(True):
    print("\n1.Add Expense\n2.View Expense\n3.Calculate Total Expense\n4.Exit")
    print("Enter your choice:")
    choice=int(input())
    if choice==1:
        Add()
    elif choice==2:
        View()
    elif choice==3:
        Cal()
    elif choice==4:
        break
    else:
        print("Invalid Choice")