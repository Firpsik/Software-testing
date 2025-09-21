class Auth:
    def __init__(self, login, password):
        self.login = login
        self.correct_password = password
        self.failed_attempts = 0
        self.locked = False
    
    def entering(self, password):
        if self.locked:
            return False
        
        if password == self.correct_password:
            self.failed_attempts = 0
            return True
        else:
            self.failed_attempts += 1
            if self.failed_attempts >= 3:
                self.locked = True
            return False