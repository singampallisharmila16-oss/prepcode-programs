class Bank:
    def __init__(self,name,balance,phone_number):
        self.name = name
        self.balance = balance
        self.phone_number = phone_number
    def percentage(self):
        print(f"yearly percent: {self.balance * 5/100}")
    def loan(self):
        eligible = False
        if self.balance > 10000:
            eligible = True
        print(f"loan eligible: {eligible}")
u1 = Bank("Aron",999,1234567890)
u1.percentage()
u1.loan()