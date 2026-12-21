from database.trader_db import *
from API.alpaca_trading import *

user_id = 1
strategy_id = 1

def update_database(direction, user, strategy):
    order = closed_orders(direction)
    data = {
        "user_id": user,
        "strategy_id": strategy,
        "symbol": 0,
        "side": 0,
        "quantity": 0,
        "entry_price": 0,
        "exit_price": 0,
        "opened_at": 0,
        "closed_at": 0

    }
    add_closed_trades(data)
