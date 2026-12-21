import os
import requests
from dotenv import load_dotenv
from datetime import datetime, timedelta, timezone

#---------------------------------- Global Variables -------------------------------------
load_dotenv()

#Long trades account
api_key = os.environ["API_KEY"]
secret_key = os.environ["SECRET_KEY"]
BASE_URL = "https://paper-api.alpaca.markets/v2"

#short trades account
s_api_key = os.environ["S_API_KEY"]
s_secret_key = os.environ["S_SECRET_KEY"]

headers = {
    "APCA-API-KEY-ID": s_api_key,
    "APCA-API-SECRET-KEY": s_secret_key,
    "accept": "application/json",
    "content-type": "application/json"
}

today = datetime.now(timezone.utc)
yesterday = today - timedelta(days=1)


def account_details():
    response = requests.get(
        url=f"{BASE_URL}/watchlists",
        headers=headers
    )
    response.raise_for_status()
    return response.json()

# account = account_details()
# print(account)
#------------------------------------- Orders -------------------------------------------
def create_order(direction, order):
    if direction == "short":
        k = {
            "APCA-API-KEY-ID": s_api_key,
            "APCA-API-SECRET-KEY": s_secret_key,
            "accept": "application/json",
            "content-type": "application/json"
        }
    else:
        k = {
            "APCA-API-KEY-ID": api_key,
            "APCA-API-SECRET-KEY": secret_key,
            "accept": "application/json",
            "content-type": "application/json"
        }

    response = requests.post(
        url=f"{BASE_URL}/orders",
        headers=k,
        json=order
    )

    return response.json()


def closed_orders(direction):
    if direction == "short":
        k = {
            "APCA-API-KEY-ID": s_api_key,
            "APCA-API-SECRET-KEY": s_secret_key,
            "accept": "application/json",
            "content-type": "application/json"
        }
    else:
        k = {
            "APCA-API-KEY-ID": api_key,
            "APCA-API-SECRET-KEY": secret_key,
            "accept": "application/json",
            "content-type": "application/json"
        }

    response = requests.get(
        url=f"{BASE_URL}/orders",
        headers=k,
        params={
            "status": "closed",
            "after": {yesterday.isoformat()},
            "until": {today.isoformat()},
        }
    )

    return response.json()

data = {
    "symbol": None,
    "side": None,
    "filled_qty": None,
    "entry_price": None,
    "exit_price": None,
    "opened_at": None,
    "closed_at": None
}

i = closed_orders("short")
for j in i:
    data["symbol"] = j["symbol"]
    data["side"] = j["side"]
    data["filled_qty"] = j["filled_qty"]
    data["entry_price"] = j["filled_avg_price"]
    data["opened_at"] = j["filled_at"]

    limit_status = j["legs"][0]["status"]
    stop_status =  j["legs"][1]["status"]

    if limit_status == "filled":
        data["exit_price"] = j["legs"][0]["filled_avg_price"]
        data["closed_at"] = j["legs"][0]["filled_at"]

    elif stop_status == "filled":
        data["closed_at"] = j["legs"][1]["filled_at"]
        data["exit_price"] = j["legs"][1]["filled_avg_price"]

    print(data)


#------------------------------------ Positions ----------------------------------------
def open_positions(direction):
    if direction == "short":
        k = {
            "APCA-API-KEY-ID": s_api_key,
            "APCA-API-SECRET-KEY": s_secret_key,
            "accept": "application/json",
            "content-type": "application/json"
        }
    else:
        k = {
            "APCA-API-KEY-ID": api_key,
            "APCA-API-SECRET-KEY": secret_key,
            "accept": "application/json",
            "content-type": "application/json"
        }

    response = requests.get(
        url=f"{BASE_URL}/orders",
        headers=k,
    )

    return response.json()

def close_position():
    close_order = requests.delete(
        f"{BASE_URL}/positions/symbol_or_asset_id",
        headers=headers,
        json={
            "symbol": "TSLA",
            "qty": 1
        },)

    close_order.raise_for_status()
    return close_order

#------------------------------------ Watchlist ----------------------------------------
def create_watchlist():
    new_watchlist = requests.post(
        f"{BASE_URL}/watchlists",
        headers=headers,
        json={
            "name": "Down",
            "symbols": ["SNAP", "F", "SOFI", "AAL", "LYFT", "NCLH", "PINS", "T", "PFE", "CCL", "BAC", "VZ", "UBER", "DAL", "GM", "KO", "CSCO", "XOM", "PLTR"]
        },)

    new_watchlist.raise_for_status()
    return new_watchlist.json()

def get_whole_watchlist():
    response = requests.get(
        f"{BASE_URL}/watchlists:by_name",
        headers=headers,
        params={"name": "Down"}
        )

    response.raise_for_status()
    watchlist = response.json()

    return watchlist

#TODO: add by name lookup
def add_symbol():
    new_symbol = requests.post(
        f"{BASE_URL}/watchlists",
        headers=headers,
        json={
            "symbol": "TSLA"
        },)

    new_symbol.raise_for_status()
    return new_symbol.json()

def delete_symbol():
    delete_asset = requests.delete(
        f"{BASE_URL}/watchlists/AAPL",
        headers=headers,
        )

    delete_asset.raise_for_status()
    return delete_asset

def delete_watchlist():
    delete_list = requests.delete(
        url=f"{BASE_URL}/watchlists",
        headers=headers
    )
    delete_list.raise_for_status()
    return
