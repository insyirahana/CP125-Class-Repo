
def is_valid_multiple(amount):
    if amount % 10 == 0:
        return True
    else:
        return False

def is_balance_sufficient(amount, balance):
    if balance >= amount:
        return True
    else:
        return False
    
def process_withdrawal(amount, balance):
    if not is_valid_multiple(amount):
        return "Invalid Amount"
    elif not is_balance_sufficient(amount, balance):
        return "Insufficient Funds"
    else:
        new_balance = balance - amount
        return new_balance

    
