import schedule, time
from utils.logger import log
from app import publish_pipeline

def start_scheduler():
    schedule.every().day.at("18:00").do(publish_pipeline)
    log('Scheduler started')
    while True:
        schedule.run_pending()
        time.sleep(30)

if __name__ == '__main__':
    start_scheduler()