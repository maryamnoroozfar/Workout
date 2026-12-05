import hashlib
import re
import pwinput
from pprint import pprint

class User:
    pattern = r"[a-zA-Z][0-9][@&*] {,4}" 

    def __init__(self, username, password):
        self.username = username
        self.password = password

    def get_name(self):
        return f"{self.username}"

    def get_password(self):
        return f"{self.password}"
    
    def __len__(self):
        return len(self.get_name())

    def __str__(self):
        return self.get_name()

    def __repr__(self):
        return f"{self.get_name()} {pwinput(self.get_password())}"

    def __bool__(self):
        if len(self.get_name()) == 0:
            return False
        return True

    def is_valid_password(self, password):
        if re.match(User.pattern, password):
            return True
        return False

    def check_password(self, password):
        if self.password == User.hashlib_password(password):
            return True
        return False

    @property
    def password(self):
        return self._password

    @password.setter
    def pasword(self, password):
        if self.is_valid_password(password):
            password = User.hashlib_password(password)
            self._password = password
        else:
            raise ValueError

    @staticmethod
    def hashlib_password(password):
        password = hashlib.sha256(password.encode("UTF-8")).hexdigest()

    def to_dict(self):
        return self.__dict__