import schedule
import datetime
import time

def display():
    print("jay ganesh")

def main():
    print("inside task schedular",datetime.datetime.now())
    schedule.every(5).seconds.do(display)
    
    while True:
        schedule.run_pending()
        time.sleep(1)
        
        
if __name__ == "__main__":
    main()