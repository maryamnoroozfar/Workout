import uuid
import re

class ValidPositiveAmount:
    def __init__(self, min_val = 0):
        self.min_val = min_val

    def __set_name__(self, owner, name):
        self.property_name = name

    def __get__(self, instance, owner):
        return instance.__dict__[self.property_name]

    def __set__(self, instance, value):
        if not isinstance(value, (int, float)):
            raise ValueError
        if value < self.min_val:
            raise ValueError
        if value:
            instance.__dict__[self.property_name] = value

class ValidAccountNumber:
    Pattern_number = r"^[0-9]{,10}$"
    def __set_name__(self, owner, name):
        self.property_name = name

    def __get__(self, instance, owner):
        return instance.__dict__[self.property_name]

    def __set__(self, instance, value):
        try:
            value_int = int(value)
            if isinstance(value_int, int):
                raise ValueError
            if not re.match(value_int, self.Pattern_number):
                raise ValueError
            if value:
                instance.__dict__[self.property_name] = value_int
        except Exception as error:
            raise ValueError

class TrackingCode(str):
    def __new__(cls, value):
        if not isinstance(value, str):
            raise ValueError 
        if value:
            value_uuid = str(uuid.uuid4(value))
            return super().__new__(cls, value_uuid)

class BaseTransaction:
    __slots__ = ('code', 'acount', 'amount')
    code = TrackingCode()
    acount = ValidAccountNumber()
    amount = ValidPositiveAmount()

    def __init__(self, code: str,acount: str, amount: float):
        self.code = code
        self.acount = acount
        self.amount = amount 
    def __str__(self):
        return f"id: {self.code}, acount: {self.acount}, amount :{self.amount}"

    def __repr__(self):
        return f"id: {self.code}, acount: {self.acount}, amount :{self.amount}"

    def __eq__(self, other):
        return isinstance(other, BaseTransaction) and self.code == other.code

    def __lt__(self, other):
        return isinstance(other, BaseTransaction) and self.amount < other.amount

    def __hash__(self):
        return hash(self.code)

class CardToCard(BaseTransaction):
    __slots__ = ('dest_account', 'balance')
    dest_account = ValidAccountNumber()
    def __init__(self, code: str, acount: str, amount: float, dest_accont: str, balance: float):
        super().__init__(code, acount, amount)
        self.dest_account = dest_accont
        self.balance = balance

    def transfer(self):
        if self.amount < self.balance:
            raise ValueError
        else:
            self.balance -= self.amount
            return self.balance

    def __repr__(self):
        return f"{self.dest_account} {self.amount}, {self.balance}"

    
class SatnaTransction(BaseTransaction):
    __slots__ = ('branch_code', 'balance', 'fee')
    amount = ValidPositiveAmount(min_val= 50000000)
    balance = ValidPositiveAmount()

    def __init__(self, code: str, acount: str, amount: float, branch_code: str, balance: float, fee: float):
        super().__init__(code, acount, amount)
        self.branch_code = branch_code
        self.balance = balance
        self.fee = fee

    def transfer(self):
        total = self.amount + self.fee
        if total > self.balance:
            raise ValueError
        self.balance -= total
        return self.balance
    



            
