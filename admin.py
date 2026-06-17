from db import Database
import hashlib

class Admin:

    def __init__(self):

        self.db = Database()

    def login(self, email, password):

        password = hashlib.md5(
            password.encode()
        ).hexdigest()

        admin = self.db.row(
            "admins",
            {
                "email": email,
                "password": password
            }
        )

        return admin