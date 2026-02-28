class AccountAlreadyExist(Exception):
    def __init__(self, message="Account already exists. Please choose a different account number."):
        self.message = message
        super().__init__(self.message)
        