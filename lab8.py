import abc
import random

class PaymentMethod(abc.ABC):
    """class for payment methods."""

    @abc.abstractmethod
    def process_payment(self, amount: float) -> bool:

        pass

    @abc.abstractmethod
    def validate(self) -> bool:

        pass


class CreditCardPayment(PaymentMethod):
    """class for credit card payments."""

    def __init__(self, card_number: str, expiry_date: str, cvv: str):
        self.card_number = card_number
        self.expiry_date = expiry_date
        self.cvv = cvv

    def process_payment(self, amount: float) -> bool:
        """processes credit card payment."""
        print(f"Processing credit card payment of ${amount:.2f}...")
        return random.random() > 0.1

    def validate(self) -> bool:
        """validates credit card information."""
        print("Validating credit card information...")
        return len(self.card_number) > 10 and len(self.cvv) == 3


class PayPalPayment(PaymentMethod):
    """class for PayPal payments."""

    def __init__(self, email: str):
        self.email = email

    def process_payment(self, amount: float) -> bool:
        """processes PayPal payment."""
        print(f"Processing PayPal payment of ${amount:.2f}...")
        return random.random() > 0.2

    def validate(self) -> bool:
        """validates PayPal email address."""
        print("Validating PayPal email...")
        return "@" in self.email


class CryptoPayment(PaymentMethod):
    """class for cryptocurrency payments."""

    def __init__(self, wallet_address: str):
        self.wallet_address = wallet_address

    def process_payment(self, amount: float) -> bool:
        """processes cryptocurrency payment."""
        print(f"Processing cryptocurrency payment of ${amount:.2f}...")
        return random.random() > 0.3

    def validate(self) -> bool:
        """validates cryptocurrency wallet address."""
        print("Validating cryptocurrency wallet address...")
        return len(self.wallet_address) > 20


def checkout(payment: PaymentMethod, amount: float) -> bool:
    """processes checkout using the given payment method."""
    if payment.validate():
        if payment.process_payment(amount):
            print("Payment successful!")
            return True
        else:
            print("Payment failed.")
            return False
    else:
        print("Invalid payment method.")
        return False


def main():
    credit_card = CreditCardPayment("1234567890123456", "12/25", "123")
    paypal = PayPalPayment("sam@yahoo.com")
    crypto = CryptoPayment("0x1234567890abcdef1234567890abcdef")

    checkout(credit_card, 100.00)
    print("-" * 20)
    checkout(paypal, 50.00)
    print("-" * 20)
    checkout(crypto, 25.00)


if __name__ == "__main__":
    main()