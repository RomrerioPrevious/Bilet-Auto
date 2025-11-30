class NotFoundAccountException(Exception):
    def __init__(self, account_name: str):
        self.message = f"Account {account_name} has not been registered."