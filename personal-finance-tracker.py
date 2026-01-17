#importing required packages to use
import pickle as p
import datetime as dt
import pymysql as db
import matplotlib.pyplot as plt
#connecting to the database 
cnx = db.connect(user='root', password='Yousuf@2005',
                              host='127.0.0.1',
                              database='Ftracker',
                              charset='utf8')
#checking wheather connect or not
print('Connected Successfully')
cmd = cnx.cursor()
# Transaction class to store the user input
class Transaction:
    def __init__(self,id,amt,cat,date,desc,type):
        self.id=id
        self.amt=amt
        self.cat=cat
        self.date=date
        self.desc=desc
        self.type=type
#this function returns the   user data  
    def __str__(self):
        return f"{self.id} {self.amt} {self.cat} {self.date} {self.desc} {self.type}"

#class to perform main feature of the project    
class FinanceTracker:
    
    def __init__(self):
        self.transactions=[]
    
    def add_transaction(self,transaction):
        self.transactions.append(transaction)
        
    def get_summary(self):
        inc=0
        exp=0
        for i in self.transactions:
            if i.type=='income':
                inc+=i.amt
            elif i.type=='expense':
                exp+=i.amt
        bal=inc-exp
        return {"income": inc ,"expense" : exp, "balance" : bal}
    
    def save_pickle(self,filename='data.txt'):
        fp=open(filename,'wb')
        p.dump(self.transactions,fp)
        fp.close()
        
    def load_pickle(self,filename='data.txt'):
        fp=open(filename,'rb')
        self.transactions = p.load(fp)
        fp.close()
        
    def save_to_db(self, cnx):
        cmd = cnx.cursor()
        
        for i in self.transactions:
            sql = f"""INSERT INTO transaction (id, amt, cat, date, `desc`, type)
              VALUES ('{i.id}', {i.amt}, '{i.cat}', '{i.date}', '{i.desc}', '{i.type}')"""
            cmd.execute(sql)
        cnx.commit()
        cnx.close()
        print("Transactions saved to MySQL!")
        
    def load_from_db(self, cnx):
        cmd = cnx.cursor()
        cmd.execute("SELECT id, amt, cat, date, 'desc', type FROM transaction")
        rows = cmd.fetchall()
        for r in rows:
            t = Transaction(r[0], r[1], r[2], r[3], r[4], r[5])
            self.transactions.append(t)
        cnx.close()
        print("Transactions loaded from MySQL!")
        
    def plot_pie_chart(self, transactions):
        categories = {}
        for e in transactions:
            if e.type == "expense":
                if e.cat in categories:
                    categories[e.cat] += e.amt
                else:
                    categories[e.cat] = e.amt

        if categories:
            plt.pie(categories.values(), labels=categories.keys(),shadow=True,radius=1.0, autopct="%1.1f%%")
            plt.title("Spending by Category")
            plt.legend()
            plt.show()
        else:
            print("No expense transactions to plot.")
            
    def plot_bar_graph(self,transactions):
        inc=0
        exp=0
        for i in self.transactions:
            if i.type=='income':
                inc+=i.amt
            elif i.type=='expense':
                exp+=i.amt
        plt.bar(["Income", "Expense"], [inc, exp])
        plt.title("Income vs Expense")
        plt.legend()
        plt.show()


pavan=FinanceTracker()
    
    
while True:
    print("Welcome to Personal Finance Tracker")
    print("1.Add Transaction")
    print("2.Show All Transaction")
    print("3.Gerenate Summary")
    print("4.Generate Pie Chart For Expenses")
    print("5.Generate Bar Graph For Income And Expenses Analysis")
    print("6.Sava Data To Pickle(Serialisation)")
    print("7.Load Data From Pickle(Deserialisation)")
    print("8.Upload Data to MySql DB (ftracker)")
    print("9.Load Data From MySql DB (ftracker)")
    print("10.Exit")
            
    ch=int(input("enter Your Choice  "))
            
    if ch==1:
        id=input("Enter id!  ")
        amt=eval(input("Enter The Amount  "))
        cat=input("Enter The Category of Transaction  ")
        date=input("Enter The Date Of Transaction In DD/MM/YYYY This Format  ")
        desc=input("Enter Description For Transaction Within 100 Characters  ")
        type=input("Enter Transaction Type (Income / Expense)  ")
        type=type.lower()
        pavan.add_transaction(Transaction(id, amt, cat, date, desc, type))
                
    elif ch==2:
        for s in pavan.transactions:
            print(s)
                    
    elif ch==3:
        summary = pavan.get_summary()
    
              
        print("----- Summary -----")
        print(f"Total Income : {summary['income']}")
        print(f"Total Expense: {summary['expense']}")
        print(f"Balance      : {summary['balance']}")
        print("-------------------")
                
    elif ch==4:
        pavan.plot_pie_chart(pavan.transactions)
                
    elif ch==5:
        pavan.plot_bar_graph(pavan.transactions)
                
    elif ch==6:
        pavan.save_pickle()
                
    elif ch==7:
        pavan.load_pickle()
            
    elif ch==8:
        pavan.save_to_db(cnx)
            
    elif ch==9:
        pavan.load_from_db(cnx)
                
    elif ch==10:
        break
            
                