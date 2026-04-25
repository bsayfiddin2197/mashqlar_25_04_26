class Bank_akk:
    def __init__(self, onwer, balanse):
        self.onwer = onwer
        self.balanse = balanse

    def deposit(self, amount):
        self.amount = amount
        amount = self.balanse + 1

    def withboard(self, amount):
        if self.balanse >= 5000:
            print(f"yechildi: {self.balanse}")
        else:
            print(f"yetarli emas: {self.balanse}")

    def show_balans(self):
        if self.balanse >= 5000:
            print(f"{self.onwer} balans: {self.balanse}")
        else:
            print(f"yetarli emas: {self.balanse}")


k1 = Bank_akk("Ali", 4999)
k1.show_balans()
