from db_init import create_db
import parcer_lenta as pl
import time

if __name__ == '__main__':
    create_db()
    while True:
        pl.job()
        time.sleep(30)