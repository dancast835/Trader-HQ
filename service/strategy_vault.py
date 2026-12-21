from service.trading_rules import *
from backend.API.alpaca_trading import *
from backend.API.alpaca_market_data import *
from service.order_builder import *
import random


def up_and_down():
    amount_per_trade = 333
    positions = []
    symbols = []
    sl_percentage = 1
    tp_percentage = 5

    l_positions = open_positions("long")
    for i in l_positions:
        positions.append(i["symbol"])

    s_positions = open_positions("short")
    for i in s_positions:
        positions.append(i["symbol"])

    clean_list = list(dict.fromkeys(positions))

    watchlist = get_whole_watchlist()
    for i in watchlist["assets"]:
        if i["symbol"] not in clean_list:
            symbols.append(i["symbol"])

    selected_symbols = random.sample(symbols, 3)

    for long in selected_symbols:
        ask_price = current_price(long)["quotes"][long]["ap"]
        qty = position_size(amount_per_trade, ask_price)

        stop_price = calculate_stop_loss("Long", sl_percentage, ask_price)
        profit_price = calculate_take_profit("Long", tp_percentage, ask_price)

        order = builder(time="gtc", order_type="market", side="buy", symbol=long, qty=qty, stop_price=stop_price, profit_price=profit_price)

        create_order("long", order)

    for short in selected_symbols:
        ask_price = current_price(short)["quotes"][short]["ap"]
        qty = position_size(amount_per_trade, ask_price)

        stop_price = calculate_stop_loss("Short", sl_percentage, ask_price)
        profit_price = calculate_take_profit("Short", tp_percentage, ask_price)

        order = builder(time="gtc", order_type="market", side="sell", symbol=short, qty=qty, stop_price=stop_price, profit_price=profit_price)

        create_order("short", order)

    return
