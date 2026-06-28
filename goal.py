from datetime import datetime
class Goal:
    def __init__(self,title,deadline,description):
        self.title=title
        self.deadline=deadline
        self.description=description
        self.steps=[]
        self.completed_steps=[]
        self.created_at = datetime.now().strftime("%Y-%m-%d %I:%M %p")
   
    def add_plan(self,AI_plan):
        #AI_plan is a list of steps
        self.steps=AI_plan
    
    def remaining_steps(self):
        rem_steps=[]
        for step_idx in range(len(self.steps)):
            if (step_idx not in self.completed_steps):
                rem_steps.append(step_idx)
        return rem_steps

    def mark_step_done(self,step_no):
        step_index=step_no-1
        if (step_index>len(self.completed_steps)):
            print("\nPlease complete the previous steps first!")
            print("\nSteps to be completed before Step",step_no,":")
            rem_steps=self.remaining_steps()
            for stp_idx in rem_steps:
                print(f"Step {stp_idx+1} : {self.steps[stp_idx]}")
                if(stp_idx==step_index-1):
                    break
        elif (step_index<len(self.completed_steps)):
            print(f"\nStep {step_no} is already completed!")
        else:
            self.completed_steps.append(step_index)
            print(f"\nStep {step_no} marked as completed!")

    def progress_percentage(self):
        return ((len(self.completed_steps)/len(self.steps))*100)
    
    def display(self):
        print(f"\nYour Goal Is : {self.title}")

        print(f"\nDescription of your goal : {self.description}")

        print("\nYour Goal Plan : ")

        for step_index in range(len(self.steps)):
            print(f"Step {step_index+1} : {self.steps[step_index]}")
        
        print("\nSteps Completed : \n")

        for step_index in self.completed_steps:
            print (f"Step {step_index+1}")
        print("\n")

        print("\nSteps Remaining : \n")

        for step_index in self.remaining_steps():
            print (f"Step {step_index+1}")
        print("\n")

        print(f"\nYour Progress Percentage is : {self.progress_percentage()}")

        if (self.progress_percentage()==100):
            print("Goal Completed!")
            print("Congratualtions!!")
            





            



        
