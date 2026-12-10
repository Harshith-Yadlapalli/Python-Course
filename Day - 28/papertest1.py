#Password strength checker
def password_check(s):
        dig=False
        upp=False
        if len(s)<8:
             return "weak"
        else:
            for i in s:
                if i.isdigit():
                    dig=True
                if i.isupper():
                    upp=True
                if dig and upp:
                    return "Strong"
            return "Weak"
n=input("Enter Password:")
print("Password is ",password_check(n))

#Bank accont System
class BankAccount:
    def balance(self,bal):
        self.bal=bal
    def deposit(self,amt):
        if amt>0:
            self.bal+=amt
            print("Deposit successfull.")
            print("Updated amount:",self.bal)
        else:
            print("Invalid amount.")
    def withdraw(self,amt):
        if amt>self.bal and amt<=0:
            print("Amount exceeded.")
        else:
            self.bal-=amt
            print("Withdraw successful.")
            print("Updated amount: ",self.bal)
    def check_balance(self,bal):
        print("Balance",self.bal)
balance=int(input("Enter a balance: "))
amount=int(input("Enter Amount: "))
if balance<1000:
    print("Cannot withdraw amount.")
else:
    b=BankAccount()
    b.balance(balance)
    op=input("Enter Operation (deposit/withdraw/checkbalance: )")
    if op=="deposit":
        b.deposit(amount)
    elif op=="withdraw":
        b.withdraw(amount)
    elif op=="check":
        b.check_balance(amount)
    else:
        print("Invalid Operation")


#Restaurant Order Analyzer
class restaurent:
    def total_revenue(orders,val):
        if val==0:
            return 0
        return orders[n-1]+restaurent.total_revenue(orders,val-1)
n=int(input("Enter number of orders: "))
od=list(map(int,input("Enter order amounts: ").split()))
total=restaurent.total_revenue(od,n)
high=max(od)
cnt=0
for i in od:
    if i>500:
        cnt+=1
print("Total revenue: ",total)
print("Highest Order: ",high)
print("Orders above 500: ",cnt)


def total_revenue(orders,val):
    if val==0:
        return 0
    return orders[val-1]+total_revenue(orders,val-1)
n=int(input("Enter number of orders: "))
od=list(map(int,input("Enter order amounts: ").split()))
if len(od)!=n:
    print("Error:")
else:
    total=total_revenue(od,n)
    high=max(od)
    cnt=0
    for i in od:
        if i>500:
            cnt+=1
    print("Total revenue: ",total)
    print("Highest Order: ",high)
    print("Orders above 500: ",cnt)

