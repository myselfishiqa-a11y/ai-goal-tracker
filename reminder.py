import schedule
import time
import threading
from storage import load_goals
from goal import Goal

def show_reminder():

    goals_list=load_goals()
    if (goals_list==[]):
        return

    print("\n"+"="*40)
    print("DAILY REMINDER!!")
    print("="*40)

    for goal in goals_list:
        remaining=goal.remaining_steps()
        if (remaining):
            next_step_idx=remaining[0]
            print(f"Goal : {goal.title}")
            print(f"Goal Description : {goal.description}")
            print(f"Goal Deadline : {goal.deadline}")
            print(f"Progress Percentage : {goal.progress_percentage():.1f}")
            print(f"\nNext Step to be done : \nStep {next_step_idx+1} : {goal.steps[next_step_idx]}")
            print ('-'*40)

def start_reminders():

    #schedule.every().day.at("09:00").do(show_reminder)
    schedule.every(1).minutes.do(show_reminder)

    def run_scheduler():
        while True:
            schedule.run_pending()
            time.sleep(30)
        
    thread = threading.Thread(target=run_scheduler, daemon=True)
    thread.start()


