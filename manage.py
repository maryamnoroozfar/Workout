import hashlib
import re 

class BaseUser:
    pattern_name = r"^[a-zA-Z]+$"
    pattern_email = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"

    def __init__(self, username, email):
        self.username = username
        self.email = email

    def get_username(self):
        return f"{self.username}"

    def get_email(self):
        return f"{self.email}"

    def __str__(self):
        return f"{self.username}, {self.email}"

    def __repr__(self):
        return f"{self.get_username()}, {self.get_email()}"

    def __len__(self):
        return len(self.username)

    def is_valid_username(self, username):
        try:
            if isinstance(username, str):
                return True
            if len(username) == 0:
                return False
            if re.match(BaseUser.pattern_name, username):
                return True
        except Exception as error:
            print("ERROR FOR NAME")

    def is_valid_email(self, email):
        try:
            if isinstance(email, str):
                return True
            if not email.endswith("@gmail.com"):
                email += "@gmail.com"
            if(
                len(email) != 0 
                and re.match(BaseUser.pattern_email, email)
            ):
                return True
        except Exception as errror:
            print("ERROR FOR EMAIL")

    @property
    def username(self):
        return self.username 

    @username.setter
    def username(self, username):
        if self.is_valid_username(username):
            self.username = username
        else:
            raise ValueError

    @property
    def email(self):
        return self.email

    @email.setter
    def email(self,email):
        if self.is_valid_email(email):
            self.email = email
        else:
            raise ValueError

    def to_dict(self):
        return self.__dict__

class User(BaseUser):
    pattern_password = r"^[a-zA-Z0-9]{6,}$"

    def __init__(self, username, email, password):
        super().__init__(username, email)
        self.password = password

    def get_password(self):
        return f"{self.password}"        
    
    def __len__(self):
        return len(self.password)

    def is_valid_password(self, password):
        try:
            if(
                isinstance (password, str)
                and re.match(User.pattern_password, password)
                and len(password) != 0
            ):
                return True 
            return False
        except Exception as error:
            print("ERROR IN PASSWORD")

    @property
    def password(self):
        return self._password

    @password.setter 
    def password(self , password):
        if self.is_valid_password(password):
            self._password = self.hash_password(password)
        else:
            raise ValueError

    @staticmethod
    def hash_password(password):
        password = hashlib.sha256(password.encode("UTF-8")).hexdigest()
        return password 

    def __str__(self):
        return f"{self.get_username()}, {self.get_email()}, {self.get_password()}"

    def __repr__(self):
        return f"{self.get_username()}, {self.get_email()}, ******* "

    
class Admin(User):  
    def __init__(self, username, email, password):
        super().__init__(username, email, password)

    def delete_user(self, targetuser: str) -> str:
        print(f"delete{targetuser}")

class Editor:
    def __init__(self, userid: int):
        self.userid = userid

    def edit_user(self, target_username: str, new_user: str):
        print(f"{self.userid}, {target_username}, {new_user}")


class SuperUser(Admin, Editor):
    def __init__(self, username, email, password, userid):
        super().__init__(username, email, password)
        Editor.__init__(self, userid)

    def show_all(self):
        return (
            f"{self.username}"
            f"{self.email}"
            f"{self.userid}"
            f"{self.password}"
        )

if __name__ == "__main__":
    try:
        superuser = SuperUser(
            username = "MaryamNoroozfar",
            email = "Maryamnro@gmail.com",
            password = "MARYAMm@1234",
            userid = 100
        )
        print(superuser.show_all())

    except Exception as error:
        print("ERROR")