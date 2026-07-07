# print("hello sir")

# from abc import ABC, abstractmethod
# class vehicle(ABC):
#     @abstractmethod
#     def engine(self):
#         pass
#     @abstractmethod
#     def wheel(self):
#         pass
# class car(vehicle):
#     def engine(self):
#         print("this is car engine")
#     def wheel(self):
#         print("this is car wheel")
# class bike(vehicle):
#     def engine(self):
#         print("this is bike engine")
#     def wheel(self):
#         print("this is bike wheel")
# c=car()
# c.engine()
# c.wheel()
# b=bike()
# b.engine()
# b.wheel()

from abc import ABC, abstractmethod

class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass

class CreditCardPayment(Payment):
    def pay(self, amount):
        print(f"Paid {amount} using Credit Card")


class UPIPayment(Payment):
    def pay(self, amount):
        print(f"Paid {amount} using UPI")


class PayPalPayment(Payment):
    def pay(self, amount):
        print(f"Paid {amount} using PayPal")

# Example Real usage (Company code style)

def process_payment(payment_method: Payment, amount):
    payment_method.pay(amount)


p1 = CreditCardPayment()
p2 = UPIPayment()

process_payment(p1, 1000)
process_payment(p2, 500)