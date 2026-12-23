from abc import ABC, abstractmethod
import re
import uuid
import hashlib

class RequiredString:
    pattern_string = r"^[a-zA-Z]+\$"

    def __set_name__(self, owner, name):
        self.property_name = name

    def __get__(self, instance, owner):
        return instance.__dict__[self.property_name]

    def __set__(self, instance, value):
        try:
            if not isinstance(value, str):
                raise ValueError("just string")
            if not re.match(self.pattern_string, value):
                raise ValueError("just string")
            if value:
                instance.__dict__[self.property_name] = value
        except Exception as error:
            print("ENTER JUST STRING")


class RequiredInt:
    pattern_int = r"^[0-9]+$"

    def __set_name__(self, owner, name):
        self.property_name = name

    def __get__(self, instance, owner):
        return instance.__dict__[self.property_name]

    def __set__(self, instance, value):
        try:
            if not isinstance(value, int):
                raise ValueError("JUST INT")
            if not re.match(self.pattern_int, str(value)):
                raise ValueError("JUST INT")
            if value:
                instance.__dict__[self.property_name] = value
        except Exception as error:
            print("ERROR")


class RequiredList:
    pattern_skills = [
        "programmer",
        "backend",
        "frontend"
    ]
    def __set_name__(self, owner, name):
        self.property_name = name

    def __get__(self, instance, owner):
        return instance.__dict__[self.property_name]

    def __set__(self, instance, value):
        try:
            if not isinstance(value, list):
                raise ValueError("ENTER LIST")
            if value:
                for item in value:
                    if not isinstance(item, str):
                        raise ValueError("ENTER JUST STR")
                    if item not in self.pattern_skills:
                        raise ValueError("ENTER JUST PATTERN SKILLS")
                instance.__dict__[self.property_name] = value
        except Exception as error:
            print("ERROR")

class InspectorMixin:
    def info(self):
        class_name = self.__class__.__name__
        print(class_name)
        for key, value in self.__dict__.items():
            print(f"{key}: {value}")

class LenMixin:
    def info(self):
        result = {}
        for key, value in self.__dict__.items():
            clean_key = key.lstrip("_")
            try:
                result[clean_key] = len(value)
                return result
            except Exception as error:
                print("ERROR")

class password:
    password_valid = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@\\(!\%*?&]"
    def __new__(cls, value: str):
        if not isinstance(value, str):
            raise ValueError("JUST INT")
        if not re.fullmatch(cls.password_valid, value):
            raise ValueError
        else:
            return super().__new__(cls, value)
        
class Employee(ABC):
    base_salary = 3000000
    __slots__ = ('_id_user', '_first_name', '_last_name')
    first_name = RequiredString()
    last_name = RequiredString()
    id_user = RequiredInt()

    def __init__(self, id_user: int, first_name: str, last_name: str):
        self.id_user = id_user
        self.first_name = first_name 
        self.last_name = last_name

    def __str__(self):
        return f"{self.id_user} : {self.first_name}, {self.last_name}"
    
    @staticmethod
    def uuid_id(id_user):
        uuid_id_user = uuid.uuid4(id_user)
        return uuid_id_user

    @abstractmethod
    def get_salary(self):
        return self.base_salary

class TechnicalEmployee(Employee):
    __slots__ = ('_skill')
    skill = RequiredList()
    skill_pay = {
        "programmer": 4000000,
        "backend": 5000000,
        "frontend": 6000000
    }
    def __init__(self, id_user: int, first_name: str, last_name: str, skill : list):
        super().__init__(id_user, first_name, last_name)
        self.skill = skill


    def get_salary(self):
        salary = self.base_salary
        unique_skills = set(self.skill)
        for item in unique_skills:
            result = self.skill_pay[item]
            salary += result
        return salary

    def __repr__(self):
        return f"TENCHICAL {self.id_user}: {self.first_name}, {self.last_name}, {self.skill}"

class Manager(Employee):
    __slots__ = ('_level_manager')
    level_valid = {
        "level-1",
        "level-2",
        "level-3"
    }
    level_pay = {
        "level-1": 5000000,
        "level-2": 6000000,
        "level-3":7000000
    }
    level_manager = RequiredString()

    def __init__(self, id_user: int, first_name: str, last_name: str, level_manager: str):
        super().__init__(id_user, first_name, last_name)
        self.level_manager = level_manager

    def valid_manager(self):
        if not self.level_manager in self.level_valid:
            raise ValueError("JUST LEVEL VALID")
        if re.match(self.level_valid, self.level_manager):
            raise ValueError("JUST LEVEL VALID")
        return True

    def get_salary(self):
        salary = self.base_salary
        unieqlevel = self.level_manager
        for item in unieqlevel:
            result= self.level_pay[item]
            salary += result
        return salary

    def __str__(self):
        return f"{self.id_user}: {self.first_name}, {self.last_name} , {self.level_manager}"

class SeniorManager(Manager):
    __slots__ = ('_password')
    senior = {
        "level-2",
        "level-3"
    }

    def __init__(self, id_user, first_name, last_name, level_manager, password):
        super().__init__(id_user, first_name, last_name, level_manager)
        self.password = password


    def change_password(self, password):
        try:
            if set(self.level_manager) in self.senior:
                new_password = input("ENTER YOUR NEW PASSWORD")
                new_password = self.hash_password(new_password)
                return new_password
            else:
                raise ValueError("U CANT CHANGE PASSWORD")
        except Exception as error:
            raise ValueError

    @staticmethod
    def hash_password(password):
        password_hash = hashlib.sha256(password.encode("UTF-8")).hexdigest()
        return password_hash()

if __name__ == "__main__":
    try:
        tech = TechnicalEmployee(101, "shabnam", "moradi", ["programmer", "backend"])
        print(tech)
        print(repr(tech))
        print("this is salary:", tech.get_salary())
        print("UUID", Employee.uuid_id())

        mgr = Manager(102, "ali", "rohi", "level-1")
        print(mgr)
        print("validmanager", mgr.valid_manager())
        print("managersalary", mgr.get_salary())

        my_pass = password("h@458")
        sinior = SeniorManager(103, "asal", "karimi", "level-2", my_pass)
        print(sinior)
        print("sinior salary", sinior.get_salary())
        print("hash password", sinior.hash_password())
        new_hash = sinior.change_password(sinior.password)
        print(new_hash)
    except Exception as error:
        print("ERROR")