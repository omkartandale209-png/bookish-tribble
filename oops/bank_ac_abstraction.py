class Bank:
    def __init__(self,ac_no,bal):
        self.ac_no = ac_no
        self.bal = bal

    def deposite(self,amount):
        self.bal = bal + amount
        print("Balance =",self.bal)


#i/p - ac no, amount
ac_no = 1000
bal= 2000
amount = 3000

b1 = Bank(ac_no, bal)
b1.deposite(amount)

