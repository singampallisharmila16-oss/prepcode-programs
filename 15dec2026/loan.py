class Loan:
    def details(self):
        name = input("enter the name: ")
        interest = float(input("enter the interest: "))
        phone = input("enter the phone: ")

        print("name: ", name)
        print("interest: ", interest)
        print("phone: ", phone)
        
        if interest >= 7:
            print("loan is eligible")
        else:
            print("loan is not eligible")
obj = Loan()
obj.details()