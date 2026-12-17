from datetime import timezone
from apscheduler.schedulers.blocking import BlockingScheduler
from service.strategy_vault import up_and_down_2

if __name__ == "__main__":
    scheduler = BlockingScheduler(timezone="America/Denver")
    scheduler.add_job(up_and_down_2, "cron", day_of_week="mon-fri", hour=7, minute=30)
    scheduler.start()