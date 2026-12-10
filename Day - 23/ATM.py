class ATM:
    bal=50000
    def __init__(self,card_no,pin):
        self.card=card_no
        self.pin=pin
    def withdraw(self,amt):
        self.amt=amt
        if self.amt<ATM.bal:
            ATM.bal-=self.amt
            print(f"{self.amt} Withdrawn, current balance is {ATM.bal}")
        else:
            print("Insufficienţ Balance")
    def deposit(self,amt):
        self.amt=amt
        ATM.bal+=self.amt
        print(f"Current Balance is {ATM.bal}")
a1=ATM(123452,3452)
a1.withdraw(5679)
a1.deposit(98765)