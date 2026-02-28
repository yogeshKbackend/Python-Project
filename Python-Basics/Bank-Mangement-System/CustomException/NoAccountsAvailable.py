class NoAccountsAvaialble(Exception):
    def __init__(self, message="No accounts available. Please create an account first."):
        self.message = message
        super().__init__(self.message)