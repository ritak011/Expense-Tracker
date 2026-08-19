import csv
from tabulate import tabulate
import os


def main():

    if not os.path.exists("tracker.csv"):
        with open("tracker.csv","w",newline="") as file:
            writer=csv.DictWriter(file,fieldnames=["date","category","amount","description"])
            writer.writeheader()
    while True:
        try:
            k=int(input("1. Add expense\n2. View all expenses\n3. View total spent\n4. View spending by category\n5. Delete an expense\n6. Exit\nEnter your choice: "))
            if k<1 or k>6:
                print("Choose from 1-6!")
                continue
            if k==1:
                add()
            elif k==2:
                u=view(1)
            elif k==3:
                totalexp()
            elif k==4:
                viewcat()
            elif k==5:
                delete()
            elif k==6:
                break
        except ValueError:
            print("Choose from 1-6!")
            continue

def add():
    while True:
        try:
            a=float(input("Enter amount: "))
            if a<0.0:
                print("Enter positive number!")
                continue
            c=input("Enter category: ")
            d=input("Enter date: ")
            k=input("Enter description(optional): ")
            print("Successfully added!")
            with open("tracker.csv","a",newline="") as file:
                writer=csv.DictWriter(file,fieldnames=["date","category","amount","description"])
                writer.writerow({"date":d,"category":c,"amount":a,"description":k})
            break
        except ValueError:
            print("Enter number!")
            continue

def view(p):
    j=int(1)
    exp=[]
    with open("tracker.csv","r") as file:
        reader=csv.DictReader(file)
        for row in reader:
            exp.append({"Sl":j,"Date":row["date"],"Category":row["category"],"Amount":row["amount"],"Description":row["description"]})
            j+=1
        if not exp:
            if p==1:
                print("No expenses")
            return None
        else:
            if p==1:
                print(tabulate(exp,headers="keys",tablefmt="grid"))
            return exp


def totalexp():
    k=0.0
    with open("tracker.csv","r") as file:
        reader=csv.DictReader(file)
        for row in reader:
            k=k+float(row["amount"])
    print(f"Total spent: {k}")


def delete():
    while True:
        try:
            if view(0)==None:
                print("No expenses remaining to delete!")
                break
            exp1=view(1)
            j=int(1)
            k=int(input("Choose expense to delete: "))
            c=int(0)
            for i in exp1:
                if i["Sl"]==k:
                    c=1
            if c!=1:
                print("Enter a valid number!")
                continue
            exp=[]
            for i in exp1:    
                if i["Sl"]!=k:
                    exp.append({"date":i["Date"],"category":i["Category"],"amount":i["Amount"],"description":i["Description"]})
            with open("tracker.csv","w",newline="") as file:
                writer=csv.DictWriter(file,fieldnames=["date","category","amount","description"])
                writer.writeheader()
                writer.writerows(exp)
            k=view(1)
            break
        except ValueError:
            print("Enter a number!")
            continue

def viewcat():
    j={}
    k=view(0)
    if k==None:
        print("No expenses!")
        return
    for i in k:
        category = i["Category"]
        amount = float(i["Amount"])
        if category in j:
            j[category] += amount
        else:
            j[category] = amount
    for cat,amt in j.items():
        print(f"Category: {cat} Total: {amt}")

 
        




if __name__=="__main__":
    main()
    