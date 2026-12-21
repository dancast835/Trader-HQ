from datetime import timezone
from apscheduler.schedulers.blocking import BlockingScheduler
from service.strategy_vault import up_and_down
from backend.trade_manager import *

if __name__ == "__main__":
    scheduler = BlockingScheduler(timezone="America/Denver")
    scheduler.add_job(up_and_down, "cron", day_of_week="mon-fri", hour=7, minute=45)
    scheduler.add_job(update_database, "cron", day_of_week="mon-fri", hour=16, minute=30, args=["long", 1, 1])
    scheduler.add_job(update_database, "cron", day_of_week="mon-fri", hour=16, minute=30, args=["short", 1, 1])
    scheduler.start()