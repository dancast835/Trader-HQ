from database.trader_db import *
from backend.API.alpaca_trading import *


def update_database(direction, user, strategy):
    data = {}

    order = closed_orders(direction)
    for i in order:
        data["user_id"] = user
        data["strategy_id"] = strategy
        data["symbol"] = i["symbol"]
        data["side"] = i["side"]
        data["filled_qty"] = i["filled_qty"]
        data["entry_price"] = i["filled_avg_price"]
        data["opened_at"] = i["filled_at"]

        limit_status = i["legs"][0]["status"]
        stop_status = i["legs"][1]["status"]

        if limit_status == "filled":
            data["exit_price"] = i["legs"][0]["filled_avg_price"]
            data["closed_at"] = i["legs"][0]["filled_at"]

        elif stop_status == "filled":
            data["exit_price"] = i["legs"][1]["filled_avg_price"]
            data["closed_at"] = i["legs"][1]["filled_at"]

        add_closed_trades(data)
