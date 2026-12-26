class BankAccount:
    
    def __init__(self,owner,balance,is_active=True):
        self.owner = owner
        self._history = []
        self.is_active = True
        self._balance = 0
        self.balance = balance
        self.is_active = is_active

    @property
    
    def balance(self):
        """دریافت موجودی"""
        return self._balance

    @balance.setter

    def balance(self,value):
        """بررسی میکنه امینت و مفدار و  تغییر موجودی """

        if not self.is_active:
            raise ValueError("حساب عزیزم مسدود است")

        if value < 0:
            raise ValueError("عزیزم موجودی نمیتونه منفی باشه")
        
        self._balance = value

    def _check_active(self):
        """برای جلوگیری انجام کار روی حساب های غیرقعال"""

        if not self.is_active:
            raise ValueError("حساب مسدوده گلم")

    def deposit(self,amount):
        """واریزی به حساب"""
        self._check_active()
        if amount <= 0:
            raise ValueError("باید مبلغ واریزی مثبت باشه عزیزم")

        self.balance = self.balance + amount
        self._history.append(f' Deposit: {amount}')
        
        

    def withdraw(self,amount):
        """برداشت از حساب"""
        self._check_active()

        if amount <= 0:
            raise ValueError("باید مثبت باشه مبلغ")

        if amount > self.balance:
            raise ValueError("عزیزم موجودیت کافی نیست")

        self.balance = self.balance - amount
        self._history.append(f'withdraw : {amount}')

    @property

    def history(self):
        """یه کپی از تاریخچه که دستکاری نشه"""
        return self._history.copy()

    def __len__(self):
        """تعداد تراکنش موفقی که ثبت شده"""
        return len(self._history)

    def __str__(self):
        """نمایش اطلاعات حساب"""
        return f'حساب{self.owner}|موجودی:{self.balance}'
    
    def __repr__(self):
        """نمایش قابل استفاده برای ساهتن دوباره شی"""
        if self.is_active:
            return f'bankAccount({self.owner!r},{self.balance!r})'
        
        return f'bankAccount({self.owner!r},{self.balance!r}) , is_active=False'

    def __eq__(self,other):
        """برابری 2 حساب بر اساس موجودی"""
        if not isinstance(other,BankAccount):
            return NotImplemented
        
        return self.balance == other.balance

    def __getitem__(self, index):
        return self._history[index]


    def __lt__(self,other):
        """کوچکتر بودن موجودی این حساب نسبت به خساب دیگه"""
        if not isinstance(other,BankAccount):
            return NotImplemented
        return self.balance < other.balance

    def __add__(self,other):
        """جمع دو حساب و ساخت یه حساب جدید"""
        if not isinstance(other,BankAccount):
            return NotImplemented

        new_owner = f'{self.owner}&{other.owner}'
        new_balance = self.balance + other.balance

        return BankAccount(new_owner,new_balance)

    def __iadd__(self,amount):
        
        self.deposit(amount)
        return self

    def close_account(self):
        """غیرفعال کردن حساب"""
        self.is_active = False

    def __float__(self):
        return float(self.balance)

    def __bool__(self):
        return self.is_active and self.balance > 0

def main():
    # ساخت حساب و نمایش اطلاعات
    account = BankAccount("Ali",5000)
    print("اطلاعات حساب اول")
    print(account)
    print("نمایش repr:" , repr(account))

    # واریز و برداشت و بررسی تاریخچه
    account.deposit(2000)
    account.withdraw(1000)

    print("\nتاریخچه تراکنش ها :",account.history)
    print("تعداد تراکنش:", len(account))
    print("اولین تاراکنش:",account[0])
    print("دومین تراکنش:",account[1])

    # بررسی اینگه تغییر کپی تاریخچه تاریخچه اضلی تغییر نده
    copied_history = account.history
    copied_history.append('fake transaction')
    print("تاریخچه اصلی بعد از تغییر کپی" , account.history)
    # اعتبارسنجی موجودی منفی
    try:
        account.balance = -500
    except ValueError as error:
        print("\nخطای موجودی منفی:", error)

    # ساخت حساب دوم
    acc2 = BankAccount("Reza", 3000)
    print("\nاطلاعات حساب دوم:")
    print(acc2)

    #تست عملگرهای مقایسه
    print("\nآیا موجودی دو حساب برابر است؟", account == acc2)
    print("آیا موجودی حساب اول بیشتر است؟", account > acc2)

    #تست عملگر جمع
    acc3 = account + acc2
    print("\nحساب حاصل از جمع دو حساب:")
    print(acc3)
    print("repr حساب سوم:", repr(acc3))

    # تست عملگر +=
    account += 1000
    print("\nموجودی حساب اول پس از account += 1000:", account.balance)
    print("تاریخچه پس از +=:", account.history)

    #غیرفعال کردن حساب و تلاش برای واریز
    account.close_account()

    try:
        account.deposit(500)
    except ValueError as error:
        print("\nخطای واریز به حساب غیرفعال:", error)

    # تست جلوگیری از تغییر مستقیم موجودی حساب غیرفعال
    try:
        account.balance = 10000
    except ValueError as error:
        print("خطای تغییر موجودی حساب غیرفعال:", error)

    # 8) تست تبدیل نوع و وضعیت منطقی
    print("\nموجودی به صورت float:", float(account))

    if account:
        print("حساب فعال است و موجودی دارد.")
    else:
        print("حساب غیرفعال است یا موجودی ندارد.")


if __name__== "__main__":
    main()