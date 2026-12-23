import hashlib

class password(str):
    def __new__(cls, raw_password):
        if not isinstance(raw_password, str):
            raise ValueError
        pass_hash = hashlib.sha256(raw_password.encode("UTF-8")).hexdigest()
        isinstance = super().__new__(cls, pass_hash)
        return isinstance

    def get_orginal(self):
        return self._orginal 

    