import uuid


class User:
    def __init__(self, first_name, last_name, email, password, gender="F"):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.password = password
        self.gender = gender

    @staticmethod
    def random():
        suffix = uuid.uuid4().hex[:8]
        return User("Alina", "Test", f"alina_{suffix}@test.com", "Test12345!")
