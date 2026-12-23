class Requiredstring:
    def __set_name__(self, owner, name):
        self.property_name = name

    def __get__(self, instance, owner):
        return instance.__dict__[self.property_name]

    def __set__(self, instance, value):
        if not isinstance(value, str):
            raise TypeError
        if value:
            instance.__dict__[self.property_name] = value
        else:
            raise ValueError

    def __delete__(self, instance):
        del instance.__dict__[self.property_name]

class User:
    first_name = Requiredstring()
    def __init__(self, first_name):
        self.first_name = first_name