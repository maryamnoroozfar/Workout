import hashlib 
import re  

class RequiredString:
    def __set_name__(self, owmer, name):
        self.propety_name = name

    def __get__(self, instance, owner):
        return instance.__dict__[self.propety_name]

    def __set__(self, instance, value):
        if isinstance(value, str):
            raise ValueError
        if value:
            instance.__dict__[self.propety_name] = value
        else:
            raise ValueError

    def __delete__(self, instance):
        del instance.__dict__[self.propety_name] 

class PositiveNumber:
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
        else:
            instance.__dict__[self.property_name] = value

    def __delete__(self, instance):
        del instance.__dict__[self.property_name]

class SkuCodeValid:
    def __set_name__(self, owner, name):
        self.propety_name = name

    def __get__(self, instance, owner):
        return instance.__dict__[self.propety_name]

    def __set__(self, instance, value):
        if not isinstance(value, str):
            raise ValueError 
        if value:
            instance.__dict__[self.propety_name] = value
            value_hash = hashlib.sha256(value.encode("UTF-8")).hexdigest()
            if value_hash == value:
                return value_hash

class Access_key_valid:
    pattern_key = r"^[1234]$"
    def __init__(self, min_len = 4):
        self.min_len = min_len

    def __set_name__(self, owner, name):
        self.property_name = name

    def __get__(self, instance, owner):
        return instance.__dict__[self.property_name]

    def __set__(self, instance, value):
        if not isinstance(value, str):
            raise ValueError 
        if value:
            instance.__dict__[self.property_name] = value
            try:
                if value == self.pattern_key:
                    change = input("YOU WANT CHANGE Y/N?")
                    if change.upper() == "Y":
                        change_key = input("ENTER YOUR NEW CODE")
                        hash_val = hashlib.sha256(change_key.encode("UTF-8")).hexdigest()
                        return hash_val
            except Exception as error:
                print("ERROR")
                    
class InspectorMixin:
    def info(self):
        class_name = self.__class__.__name__
        print(f"{class_name}")
        for key, value in self.__dict__.items():
            print(f"{key}: {value}")

class LenMixin:
    def len_info(self):
        len_class = {}
        for key, velue in self.__dict__.items():
            cleen_key = key.lstrip("_")
            try:
                len_class[cleen_key] = len(velue)
            except Exception as error:
                raise ValueError
        return len_class

class ProductSKU(str):
    def __new__(cls, value):
        if isinstance(value, str):
            raise ValueError
        clean_value = value.replace(" ", "").upper()
        if not clean_value.startswith("PROD"):
            raise ValueError
        return super().__new__(cls, clean_value)
        
def CurrenctyRial(int):
    def __new__(cls, value):
        if not isinstance(value, int):
            raise ValueError
        value = int(value)
        if value < 0:
            raise ValueError
        else:
            return super().__new__(cls, value)

def WarehouseKey(str):
    pattern


class Person(InspectorMixin, LenMixin):
    first_name = RequiredString()
    last_name = RequiredString()
    def __init__(self, first_name, last_name):
        self.first_name = first_name 
        self.last_name = last_name

class WarehouseStock:
    sku_ccode = SkuCodeValid()
    stock_count = PositiveNumber()

    def __init__(self, sku_code, stock_count):
        self.sku_code = sku_code
        self.stock_count = stock_count

class WarehouseKeeper(Person, WarehouseStock):
    warehouse_name = RequiredString()

    def __init__(self, first_name, last_name, sku_code, stock_count, warehouse_name):
        Person.__init__(self, first_name, last_name)
        WarehouseStock.__init__(self, sku_code, stock_count)
        self.warehouse_name = warehouse_name

class Access_key(WarehouseKeeper):
    access_key = Access_key_valid()

    def __init__(self, first_name, last_name, sku_code, stock_count, warehouse_name, access_key):
        WarehouseKeeper.__init__(self, first_name, last_name, sku_code, stock_count, warehouse_name)
        self.access_key = access_key


