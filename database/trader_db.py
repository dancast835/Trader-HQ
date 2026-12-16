import sqlite3

conn = sqlite3.connect("test.db")

cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS strategies (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL UNIQUE,
        name TEXT NOT NULL UNIQUE,
        active INTEGER NOT NULL DEFAULT 0
            CHECK (active IN (0, 1))
    );
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS trading_rules (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL UNIQUE,
        position_size INTEGER NOT NULL,
        stop_loss INTEGER NOT NULL,
        take_profit INTEGER NOT NULL,
        trailing_stop INTEGER NOT NULL
    );
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS trade_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        strategy_id INTEGER NOT NULL,
        symbol TEXT NOT NULL,
        side TEXT NOT NULL,
        quantity INTEGER NOT NULL,
        entry_price INTEGER NOT NULL,
        exit_price INTEGER NOT NULL, 
        opened_at DATE NOT NULL,
        closed_at DATE NOT NULL,
        broker_order_id INTEGER NOT NULL UNIQUE
    );
""")

conn.commit()

def add_closed_trades(data):
    cursor.executemany("INSERT INTO trade_history VALUES"
                       "(?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", data)
    conn.commit()