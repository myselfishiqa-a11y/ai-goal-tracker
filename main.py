from goal import Goal
from ai_planner import generate_plan
from storage import save_goals,load_goals
from reminder import start_reminders

def show_menu():
    print("\n=============================")
    print("       AI GOAL TRACKER       ")
    print("=============================")
    print("1. Add New Goal")
    print("2. View All Goals")
    print("3. Mark Step as Done")
    print("4. Undo a Step")
    print("5. Delete a Goal")
    print("6. Exit")
    print("=============================")

def add_goal():
    title=input("Enter your goal title(Eg. Learning French):")
    description=input("Enter a description of your goal(Eg. Going to France for job):")
    deadline=input("Enter the deadline for your goal(Eg. 2 months):")
    goal=Goal(title,deadline,description)
    print("\nGenerating plan for your goal...")
    AI_plan=generate_plan(goal)
    if (AI_plan==[]):
        print("\nCouldn't generate plan, please try again!")
    else:
        goal.add_plan(AI_plan)
        print("\nYour AI-Generated plan:")
        for i in range(len(AI_plan)):
            print(f"Step {i+1} : {AI_plan[i]}")
        goals_list.append(goal)
        save_goals(goals_list)
        print("\nGoal saved!")

def view_goals():
    if (goals_list==[]):
        print("\nNo goals added! Add a goal first.")
        return
    else:
        for i in range(len(goals_list)):
            print(f"\n--- Goal {i+1} ---")
            goals_list[i].display()

def mark_step():
    if (goals_list==[]):
        print("\nNo goals added! Add a goal first.")
        return
    else:
        print("\nYour Goals Are:")
        view_goals()
        goal_no=int(input("\nEnter Goal Number in which step is to be marked as done:"))
        if (not 1<=goal_no<=len(goals_list)):
            print("\nInvalid goal number. Pls try again.")
        else:
            goal=goals_list[goal_no-1]
            if (goal.progress_percentage()==100):
                print("Goal already completed!")
                return
            print("\nYour goal plan is:")
            plan=goal.steps
            for i in range(len(plan)):
                print(f"Step {i+1} : {plan[i]}")
            print("\nSteps remaining for goal completion are:")
            remaining=goal.remaining_steps()
            for step_idx in remaining:
                print (f"Step {step_idx+1}")
            step_no=int(input("Enter the Step No which is to be marked as done."))
            goal.mark_step_done(step_no)
            save_goals(goals_list)

def delete_goal():
    if (goals_list==[]):
        print("\nNo goals added!Add a goal first.")
        return
    print("Your current goals are:\n")
    for goal_idx in range(len(goals_list)):
        print(f"Goal {goal_idx+1} : {goals_list[goal_idx].title}")
    goal_no=int(input("Enter goal number to be deleted:"))
    try:
        goals_list.pop(goal_no-1)
        print("Goal deleted successfully!")
        save_goals(goals_list)
    except IndexError:
        print("Goal not found!")
        return
    
def undo_step():
    if (goals_list==[]):
        print("\nNo goals added!Add a goal first.")
        return
    print("Your current goals are:\n")
    for goal_idx in range(len(goals_list)):
        print(f"Goal {goal_idx+1} : {goals_list[goal_idx].title}")
    goal_no=int(input("\nEnter goal number whose step is to be undone:"))
    try:
        goal=goals_list[goal_no-1]
        print("Completed steps for your goal are:\n")
        for step_idx in goal.completed_steps:
            print(f"Step {step_idx+1} : {goal.steps[step_idx]}")
        step_no=int(input("\nEnter the step number which is to be undone:"))
        try:
            goal.completed_steps.pop(step_no-1)
            print(f"Step {step_no} undone successfully!")
            save_goals(goals_list)
        except IndexError:
            if (not 0<=step_no-1<=len(goal.steps)):
                print("Step number not found in goal plan.")
            else:
                print("Step number already incomplete so cannot be undone.")
    except:
        print("Goal not found!")

def main():
    while True:
        show_menu()
        choice=input("Enter your choice(1-6):")
        if (choice=="1"):
            add_goal()
        elif (choice=="2"):
            view_goals()
        elif (choice=="3"):
            mark_step()
        elif (choice=="4"):
            undo_step()
        elif (choice=="5"):
            delete_goal()
        elif (choice=="6"):
            print("Keep working on your goals!Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

goals_list=load_goals()
start_reminders()
main()


