#from datatime import data
from pathlib import path
import json

def get_today() -> str :
    '''returns the date of today,use this tool when you want to know what the date is today'''
    return date.today().isoformat()


def get_courses() -> list :
    '''returns a list of all the courses,use when you need to know what courses you have'''
    try:
        with open(COURSES_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)

        if len(data) > 0:
            return data
        return "No courses found."

    except Exception as e:
        return f"Error reading courses: {e}"

def get_assignments(course_name: str) -> list | str :
    '''gets course name , and returns a list of assignments and their date'''


    try:
        #read the file assignments.json and put him to the variable data:
        with open(ASSIGNMENTS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)

        #create a new empty list for the results
        results = []

        #moving forward for every assignment in assignments.json
        for item in data:

            #ask 
            if item["course"] == course_name:
                #if yes,we append the new assignment to the new list of the results
                results.append(item)
            
        #check the length of the new list
        if len(results)>0:
            return results
            
        else:
            return "There is no assignments in this course\n"
    
    except Exception as e:
        return f"Error reading assignments: {e}"



def get_upcoming_deadlines(days:int) -> list :
    '''gets amount of days, and returns a list of the assignments that their deadline is the days'''

def add_course(name:str , lecturer:str , credits:int) -> bool :
    '''gets course name , the name of the lecturer , and num of credits , returns 1 for approval and 0 for error'''

def add_assignment(course_name:str , title:str , due_date:str ,weight:float) -> bool :
    '''gets course name, title , his due_date and weight , returns 1 for approval and 0 for error'''

def add_note(course_name:str , note:str) -> int :
    '''gets coure name , note , and returns a 1 for confirmation'''



if __name__ == "main" :
