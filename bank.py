class bank:
    def __init__(self,dep,wid,bal):
        self.d=dep
        self.w=wid
        self.b=bal
    def deposit(self):
        print("deposit amount:",self.d)
    def wid(self):
        print("withdraw amount:",self.w)
    def balance(self):
        b=self.d-self.w
        print("balance:",b)
    def display(self):
        a.deposit()
        a.wid()
        if self.w>self.d:
            print("insufficient balance")
        else:
            a.balance()
a=bank(5000,3000,0)
a.display()
