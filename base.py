import re
import hashlib

class BaseUser:
    pattern_name = r"^[a-zA-Z]+$"
    pattern_email = r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"

    def __init__(self, username, email):
        self.username = username
        self.email = email

    def get_userrname(self):
        return f"{self.username}"

    def get_email(self):
        return f"{self.email}"

    def __str__(self):
        return f"{self.get_userrname()} , {self.get_email()}"

    def __repr__(self):
        return f"{self.get_userrname()}, {self.get_email()} "

    def __len__(self):
        return len(self.username)

    def is_valid_name(self, username):
        if len(username) == 0:
            return False
        if not isinstance(username, str):
            return False
        if re.match(BaseUser.pattern_name, username):
            return True
        return False
    
    def is_valid_email(self, email):
        if len(email) == 0:
            return False
        if not email.endswith("@gmail.com"):
            email =+ "@gmail.com"
        if re.match(BaseUser.pattern_email, email):
            return True 
        return False

    @property
    def username(self):
        return self._username 

    @username.setter
    def username(self, username):
        if self.is_valid_name(self, username):
            self._username = username
        else:
            raise ValueError

    @property
    def email(self):
        return self._email 

    @email.setter
    def email(self, email):
        if self.is_valid_email(self, email):
            self._email = email
        else:
            raise ValueError

    def to_dict(self):
        return self.__dict__

class User(BaseUser):
    pattern_password = r"[a-zA-Z][0-9]+"
    def __init__(self, username, email, password):
        super().__init__(username, email)
        self.password = password

    def get_password(self):
        return self.password

    def __len__(self):
        return len(self.password)

    def __str__(self):
        return self.password

    def __repr__(self):
        return f"{self.password}"
    
    def is_valid_paswword(self, password):
        if len(password) == 0:
            return False
        if re.match(User.pattern_password, password):
            return True
        else:
            raise ValueError

    @property 
    def password(self):
        return self._password 

    @password.setter
    def password(self, password):
        if self.is_valid_paswword(self, password):
            password = User.hash_password(password)
            self._password = password
        else:
            raise ValueError

    @staticmethod
    def hash_password(password):
        password = hashlib.sha256(password.encode("UTF-8")).hexdigest()
        return password

    