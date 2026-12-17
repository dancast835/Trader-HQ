import math


def position_size(amount_per_trade, current_price):
    trade_size =  math.floor(amount_per_trade / current_price)

    return trade_size

def calculate_stop_loss(order_type, percentage, current_price):
    percentage = percentage / 100
    price_difference = current_price * percentage

    if order_type == "Long":
        stop_loss = round(current_price - price_difference, 2)

    elif order_type == "Short":
        stop_loss = round(current_price + price_difference, 2)

    else:
        return False

    return stop_loss

def calculate_take_profit(order_type, percentage, current_price):
    percentage = percentage / 100
    price_difference = current_price * percentage

    if order_type == "Long":
        profit_price = round(current_price + price_difference, 2)

    elif order_type == "Short":
        profit_price = round(current_price - price_difference, 2)

    else:
        return False

    return profit_price
