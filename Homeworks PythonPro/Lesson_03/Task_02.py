from abc import ABC, abstractmethod


class Payment(ABC):
    @abstractmethod
    def get_amount(self):
        pass

    @abstractmethod
    def get_description(self):
        pass

    @abstractmethod
    def process(self):
        pass
      
class BasicPayment(Payment):
    def __init__(self, amount):
        self.amount = amount
      
    def get_amount(self):
        return self.amount
      
    def get_description(self):
        return "Базовий платіж"
      
    def process(self):
        return (f"Обробка платежу на суму{self.amount} грн")

class PaymentDecorator(Payment):
    def __init__ (self, payment):
        self._payment = payment
      
    def get_amount(self):
        return self._payment.get_amount()
      
    def get_description(self):
        return self._payment.get_description()
      
    def process(self):
        return self._payment.process()

class CommissionDecorator(PaymentDecorator):
    def get_amount(self):
        return self._payment.get_amount() * 1.02

    def get_description(self):
        return self._payment.get_description() + " + комісія 2%"

class TaxDecorator(PaymentDecorator):
    def get_amount(self):
        return self._payment.get_amount() * 1.05
      
    def get_description(self):
        return self._payment.get_description() + " + податок 5%"
      
class InsuranceDecorator(PaymentDecorator):

    def get_amount(self):
        return self._payment.get_amount() + 20

    def get_description(self):
        return self._payment.get_description() + " + фіксована вартість страхування в 20 грн"
      
class LoggingDecorator(PaymentDecorator):

    def process(self):
        print (f"Логування платежу")
        return self._payment.process()

class NotificationDecorator(PaymentDecorator):

    def process(self):
        print (f"Успішне виконання платежу")
        return self._payment.process()
      



payment = BasicPayment(1000)

payment = CommissionDecorator(payment)
payment = TaxDecorator(payment)
payment = InsuranceDecorator(payment)
payment = LoggingDecorator(payment)
payment = NotificationDecorator(payment)

print("Сума =>", payment.get_amount())
print("Опис =>", payment.get_description())

payment.process()


payment = BasicPayment(1000)

payment = CommissionDecorator(payment)
payment = InsuranceDecorator(payment)
payment = TaxDecorator(payment)

print(payment.get_amount())
  
payment = BasicPayment(1000)

payment = InsuranceDecorator(payment)
payment = CommissionDecorator(payment)
payment = TaxDecorator(payment)

print(payment.get_amount())  

payment = BasicPayment(1000)
payment = TaxDecorator(payment)
payment = CommissionDecorator(payment)
payment = InsuranceDecorator(payment)

print(payment.get_amount())  
