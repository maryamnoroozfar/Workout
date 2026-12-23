import hashlib
import re
import uuid 

class RequiredString:
    def __set_name__(self, owner, name):
        self.property_name = name

    def __get__(self, instance, owner):
        return instance.__dict__[self.property_name]

    def __set__(self, instance, value):
        if not isinstance(value, str):
            raise ValueError
        if value:
            instance.__dict__[self.property_name] = value
        else:
            return ValueError

    def __delete__(self, instance):
        del instance.__dict__[self.property_name]

class PositiveNumber:
    def __init__(self, min_val = 0):
        self.min_val = min_val 

    def __set_name__(self, owner, name):
        self.property_name = name

    def __get__(self, instance, owner):
        return instance.__dict__[self.property_name]

    def __set__(self, instance, value):
        if not isinstance(value, (int,float)):
            raise ValueError
        if value < self.min_val:
            return ValueError
        else:
            instance.__dict__[self.property] = value

class IdUuid:
    def __set_name__(self, owner, name):
        self.property_name = name
    
    def __get__(self, instance, owner):
        return instance.__dict__[self.property_name]

    def __set__(self, instance, value):
        if not isinstance(value, int):
            raise ValueError
        if value:
            instance.__dict__[self.property_name] = str(uuid.uuid4(value))
        else:
            raise ValueError

class SkillsValidator:
    def __set_name__(self, owner, name):
        self.property_name = name 

    def __get__(self, instance, owner):
        return instance.__dict__[self.property_name]

    def __set__(self, instance, value):
        if value is None:
            value = []
        if not isinstance(value, list):
            raise ValueError
        list_skills = []
        for item in value:
            if not isinstance(item, str):
                raise ValueError
        list_skills.append(item)
        instance.__dict__[self.property_name] = list_skills

class CostValidate:
    def __set_name__(self, owner, name):
        self.property_name = name 

    def __get__(self, instance, owner):
        return instance.__dict__[self.property_name]

    def __set__(self, instance, value):
        if not isinstance(value, (int, float)):
            raise ValueError
        if value < 0:
            raise ValueError
        all_budget = instance.budget
        if value > all_budget:
            raise ValueError
        else:
            instance.budget -= value
            instance.__dict__[self.property_name] = value

class SecretValid:
    pattern_code = r"^1234$"

    def __set_name__(self, owner, name):
        self.property_name = name

    def __get__(self, instance, owner):
        return isinstance.__deict__[self.property_name]

    def __set__(self, instance, value):
        if not isinstance(value, str):
            raise ValueError
        if len(value) <4:
            print("Error")
        if value not in self.pattern_code:
            raise ValueError
        else:
            instance.__dict__[self.property_name]

class SeniorityLevelValid:
    pattern_level = {
        "level-1",
        "level-2",
        "level-3"
    }
    def __set_name__(self, owner, name):
        self.property_name = name

    def __get__(self, instance, owner):
        return instance.__dict__[self.property_name]

    def __set__(self, instance, value):
        if not isinstance(value, str):
            raise ValueError
        if value not in self.pattern_level:
            raise ValueError
        elif value:
            instance.__dict__[self.property_name] = value 
        else:
            raise ValueError

class InspectorMixin:
    def info(self):
        class_name = self.__class__.__name__
        for key,value in self.__dict__.items():
            print(f"{key}:{value}")

class LenMIxin:
    def get_len(self):
        result = {}
        for key, value in self.__dict__.items():
            try:
                result[key] = len(value)
            except Exception as error:
                print("ERROR")
        return result

class person(InspectorMixin, LenMIxin):
    first_name = RequiredString()
    last_name = RequiredString()

    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name= last_name

class UserId(person):
    user_id = IdUuid()
    def __init__(self, first_name, last_name, user_id):
        super().__init__(first_name, last_name)
        self.user_id = user_id

class Researcheer(UserId):
    skills = SkillsValidator
    def __init__(self, first_name, last_name, user_id, skills = None):
        super().__init__(first_name, last_name, user_id)
        self.skills = skills

class LabDirectore(Researcheer):
    lab_name = RequiredString()
    budget = PositiveNumber()
    cost = CostValidate()
    def __init__(self, first_name, last_name, user_id, skills=None, lab_name, budget, cost):
        super().__init__(first_name, last_name, user_id, skills)
        self.lab_name = lab_name
        self.budget = budget
        self.cost = cost
    
class SyatemAccess:
    secret_code = SecretValid()
    def __init__(self, secret_code):
        self.secret_code = secret_code

class PrincipalInvestigator(Researcheer, SyatemAccess):
    grant_title = RequiredString()
    def __init__(self, first_name, last_name, user_id, secret_code,grant_title, skills=None):
        Researcheer.__init__(self, first_name, last_name, user_id, skills)
        SyatemAccess.__init__(self, secret_code)
        self.grant_title = grant_title

class SiniorOfficer(person):
    senior_level = SeniorityLevelValid
    def __init__(self, first_name, last_name, senior_level):
        super().__init__(first_name, last_name)
        self.senior_level = senior_level

class AccessLevelValidator:
    pattern_allowed = {
        "level-2",
        "level-3"
    }
    def check_access(self, level):
        if not isinstance(level, SiniorOfficer):
            raise ValueError
        if level.senior_level in self.pattern_allowed:
            return True 
        else:
            return False

class ChangeSecretCode(SiniorOfficer, SyatemAccess):
    level = AccessLevelValidator()

    def __init__(self, first_name, last_name, senior_level, secret_code = "1234"):
        SiniorOfficer.__init__(self, first_name, last_name, senior_level)
        SyatemAccess.__init__(self, secret_code)

    def change_code(self, new_code):
        if not self.level.check_access(self):
            raise ValueError
        if(
            not isinstance(new_code, str )
            and len(new_code) < 4
        ):
            self.__dict__["secret_code"] = new_code
            

