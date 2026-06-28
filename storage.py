import json
import os
from goal import Goal

FILE_NAME="goals_data.json"

def save_goals(goals_list):
    goals_data=[]
    for goal in goals_list:
        goals_data.append({"Title":goal.title , "Description":goal.description , "Deadline":goal.deadline , 
        "Steps":goal.steps , "Completed Steps":goal.completed_steps , "Created at":goal.created_at})

    with open(FILE_NAME,'w') as f:
        json.dump(goals_data,f,indent=4)

def load_goals():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME,"r") as f:
        data=json.load(f)
    goals_list=[]
    for item in data:
        goal=Goal(item["Title"],item["Deadline"],item["Description"])
        goal.steps=item["Steps"]
        goal.completed_steps=item["Completed Steps"]
        goal.created_at=item["Created at"]
        goals_list.append(goal)
    
    return goals_list