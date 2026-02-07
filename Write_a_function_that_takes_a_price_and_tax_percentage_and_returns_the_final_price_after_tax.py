def final_price(price, tax_percent):
    tax_amount = price * (tax_percent / 100)
    return price + tax_amount