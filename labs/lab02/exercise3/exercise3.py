
def get_rate_per_kg(destination):
    if destination == "Domestic":
        return 5
    else:
        return 15
    
def get_express_charge(is_express):

    if is_express == "Yes":
        return 10
    else:
        return 0
        
def calculate_shipping_quote(weight, destination, is_express):
    rate = get_rate_per_kg(destination)
    express_charge = get_express_charge(is_express)

    final_quote = (weight * rate) + express_charge

    return final_quote
