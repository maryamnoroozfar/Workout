import hashlib
import re
import uuid

class PrintMixin:
    def info(self):
        class_name = self.__class__.__name__
        print(f"--{class_name}--")
        for key, value in self.__dict__.items():
            key_cleen = key.lstrip("_")
            print(f"{key_cleen}: {value}")

class LenMixin:
    def get_len(self):
        len_user = {}
        for key, value in self.__dict__.items():
            key_cleen = key.lstrip("_")
            try:
                len_user[key_cleen] = len(value)
            except Exception as error:
                print("ERROR")
        return len_user

class User(PrintMixin, LenMixin):
    patttern_name = r"^[a-zA-Z]{4,}$"
    pattern_password = r"^[a-zA-Z0-9@#*]{6,}$"
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def is_valid_name(self, username):
        if(
            isinstance(username, str)
            and re.match(User.patttern_name, username)
            and len(username) >= 4
        ):
            return True 
        else:
            raise ValueError

    def is_valid_password(self, password):
        if(
            isinstance(str, password)
            and re.match(User.pattern_password, password)
            and len(password) >=6
        ):
            return True 
        else:
            return False

    @property
    def username(self):
        return self._username

    @username.setter
    def username(self, username):
        if self.is_valid_name(username):
            self._username = username
        else:
            return False

    @property
    def password(self):
        return self._password 

    @password.setter 
    def password(self, password):
        if self.is_valid_password(password):
            password = self.hash_password(password)
            self._password = password
            return password
        else:
            raise ValueError

    @staticmethod
    def hash_password(password):
        password = hashlib.sha256(password.encode("UTF-8")).hexdigest()
        return password 

class Admin:
    secret_token = "None"
    Valid_levels = {
        "level_1",
        "level_2",
        "level_3"
    }

    def __init__(self, token = "None", clearance_level = "level-1"):
        self.clearance_level = clearance_level
        self.token = token

    @staticmethod
    def generate_token(secret, token):
        if secret == Admin.secret_token:
            token = str(uuid.uuid4())
            return token
        else:
            raise ValueError
    
    def set_clearance(self, new_level):
        if new_level not in Admin.Valid_levels:
            raise ValueError
        else:
            return True

    @property
    def clearance_level(self):
        return self._clearance_level

    @clearance_level.setter
    def clearance_level(self, new_level):
        self._clearance = self.set_clearance(new_level)
        return self._clearance
    
    @property
    def token(self):
        return self._token

    @token.setter
    def token(self, token):
        self._token = self.generate_token(token)
        return self._token
    
class AdminManager(User, Admin):
    Valid_department = {
        "IT",
        "SECURITY",
        "FINACE",
        "HR",
        "SUPPOTR"
    }
    def __init__(self, username, password, token = "None", clearance_level = "level-2", department):
        User.__init__(self, username, password)
        Admin.__init__(self, token, clearance_level)
        self.department = department

    @property
    def department(self):
        return self._department 

    @department.setter
    def department(self, new_department):
        if new_department not in self.Valid_department:
            raise ValueError
        else:
            self._department = new_department

    def valid_admin(self, admin_obj, new_level):
        if self.clearance_level in {
            "level_2",
            "level_3"
        }:
            admin_obj.set_clearance(new_level)
        else:
            print("ERROR")

class staff(User):
    def __init__(self, username, password, staff_code):
        super().__init__(username, password)
        self.staff_code = staff_code

    def is_valid_staff_code(self, staff_code):
        if not isinstance(staff_code, str):
            raise ValueError
        else:
            return True

    def uuid_staff(self, staff_code):
        staff_code = str(uuid.uuid4())
        return staff_code

    @property
    def staff_code(self):
        return self._staff_code
    
    @staff_code.setter 
    def staff_code(self, staff_code):
        if self.is_valid_staff_code(staff_code):
            self._staff_code = self.uuid_staff(staff_code)
            return self._staff_code
        else:
            raise ValueError

class Guard(staff):
    Valid_zones = {
        "GATE",
        "LOBBY",
        "SERVERROOM",
        "PARKING"
    }
    def __init__(self, username, password, staff_code, shift_zone = "GATE"):
        super().__init__(username, password, staff_code)
        self.shift_zone = shift_zone

    def is_valid_zone(self, zone):
        if(
            isinstance(str, zone)
            and zone in self.Valid_zone()
        ):
            return True
        else:
            raise ValueError

    @property
    def shift_zone(self):
        return self._shift_zone

    @shift_zone.setter
    def shift_zone(self, zone):
        if not self.is_valid_zone(zone):
            raise ValueError
        else:
            self._shift_zone = zone

class Employee(User):
    pattern_id = r"^[0-9]+$"
    def __init__(self, username, password, employee_id, skills = None):
        super().__init__(username, password)
        self.employee_id = employee_id
        self.skills = skills

    def is_valid_id(self, employee_id):
        if(
            isinstance(employee_id, str)
            and re.match(self.pattern_id, employee_id)
        ):
            return True
        return False

    def add_skills(self, name_skills):
        self.skills.append(name_skills)
        print(f"THIS IS SKILLS{self.skills}")

    @property
    def employee_id(self):
        return self._employee_id 

    @employee_id.setter
    def employee_id(self, employee_id):
        if self.is_valid_id(employee_id):
            self._employee_id = self.hash_id(employee_id)
        else:
            raise ValueError

    @staticmethod
    def hash_id(employeee_id):
        employeee_id = str(uuid.uuid4())
        return employeee_id