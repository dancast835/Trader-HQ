import os
import requests
from dotenv import load_dotenv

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
def create_long_order(order):
    new_order = requests.post(
        f"{BASE_URL}/orders",
        headers={
            "APCA-API-KEY-ID": api_key,
            "APCA-API-SECRET-KEY": secret_key,
            "accept": "application/json",
            "content-type": "application/json"
        },
        json=order)

    print("ORDER SENT:", order)
    print("STATUS:", new_order.status_code)
    print("ALPACA RESPONSE:", new_order.text)

    new_order.raise_for_status()
    return new_order.json()


def create_short_order(order):
    new_order = requests.post(
        f"{BASE_URL}/orders",
        headers={
            "APCA-API-KEY-ID": s_api_key,
            "APCA-API-SECRET-KEY": s_secret_key,
            "accept": "application/json",
            "content-type": "application/json"
        },
        json=order)

    print("ORDER SENT:", order)
    print("STATUS:", new_order.status_code)
    print("ALPACA RESPONSE:", new_order.text)

    new_order.raise_for_status()
    return new_order.json()

#------------------------------------ Positions ----------------------------------------
def open_long_positions():
    positions = requests.get(
        f"{BASE_URL}/positions",
        headers={
            "APCA-API-KEY-ID": api_key,
            "APCA-API-SECRET-KEY": secret_key,
            "accept": "application/json",
            "content-type": "application/json"
        }
    )

    positions.raise_for_status()
    return positions.json()

def open_short_positions():
    positions = requests.get(
        f"{BASE_URL}/positions",
        headers={
            "APCA-API-KEY-ID": s_api_key,
            "APCA-API-SECRET-KEY": s_secret_key,
            "accept": "application/json",
            "content-type": "application/json"
        }
    )

    positions.raise_for_status()
    return positions.json()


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


def add_symbol():
    new_symbol = requests.post(
        f"{BASE_URL}/watchlists/{watchlist_id}",
        headers=headers,
        json={
            "symbol": "TSLA"
        },)

    new_symbol.raise_for_status()
    return new_symbol.json()

def delete_symbol():
    delete_asset = requests.delete(
        f"{BASE_URL}/watchlists/{watchlist_id}/AAPL",
        headers=headers,
        )

    delete_asset.raise_for_status()
    return delete_asset

def get_whole_watchlist():
    response = requests.get(
        f"{BASE_URL}/watchlists:by_name",
        headers=headers,
        params={"name": "Down"}
        )

    response.raise_for_status()
    watchlist = response.json()

    return watchlist


def delete_watchlist():
    delete_list = requests.delete(
        url=f"{BASE_URL}/watchlists/{watchlist_id}",
        headers=headers
    )
    delete_list.raise_for_status()
    return
