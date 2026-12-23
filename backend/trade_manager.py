from database.trader_db import *
from backend.API.alpaca_trading import *


def update_database(direction, user, strategy):


    order = closed_orders(direction)
    for i in order:
        data = {
            "user_id": user,
            "strategy_id": strategy,
            "symbol": i["symbol"],
            "side": i["side"],
            "filled_qty": i["filled_qty"],
            "entry_price": i["filled_avg_price"],
            "opened_at": i["filled_at"]
        }

        if i["legs"] is not None:

            limit_status = i["legs"][0]["status"]
            stop_status = i["legs"][1]["status"]

            if limit_status == "filled":
                data["exit_price"] = i["legs"][0]["filled_avg_price"]
                data["closed_at"] = i["legs"][0]["filled_at"]

                add_closed_trades(data)

            elif stop_status == "filled":
                data["exit_price"] = i["legs"][1]["filled_avg_price"]
                data["closed_at"] = i["legs"][1]["filled_at"]

                add_closed_trades(data)


