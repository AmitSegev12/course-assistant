from datetime import date,timedelta
from pathlib import Path
import json
import os

#הגדרת הנתיב לקבצי הנתונים שנבנה ביחס למיקום הקובץ
DATA_DIR = Path(__file__).parent / "data"
COURSES_FILE = DATA_DIR / "courses.json"
ASSIGNMENTS_FILE = DATA_DIR / "assignments.json"
NOTES_FILE = "data/notes.json"

DATA_DIR = Path(__file__).parent / "data"  # added
COURSES_FILE = DATA_DIR / "courses.json"
ASSIGNMENTS_FILE = DATA_DIR / "assignments.json"
NOTES_FILE = DATA_DIR / "notes.json"


def get_today() -> str:
    '''returns the date of today, use this tool when you want to know what the date is today'''
    return date.today().isoformat()


def get_courses() -> list | str:  # was: def get_courses() -> list :
    '''returns a list of all the courses, use when you need to know what courses you have'''
    try:
        with open(COURSES_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)

        if len(data) > 0:
            return data
        return "No courses found."

    except Exception as e:
        return f"Error reading courses: {e}"


def get_assignments(course_name: str) -> list | str:
    '''gets course name, and returns a list of assignments and their date'''
    try:
        with open(ASSIGNMENTS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)

        results = []

        for item in data:
            if item["course"] == course_name:
                results.append(item)

        if len(results) > 0:
            return results
        else:
            return "There is no assignments in this course\n"

    except Exception as e:
        return f"Error reading assignments: {e}"



def get_upcoming_deadlines(days:int) -> list :
    '''gets amount of days, and returns a list of the assignments that their deadline is the days'''
    try:
        #at first , we need to read from the file , before we are going to write him.
        with open(ASSIGNMENTS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        
        #new list to all the assignments we need to submit until days
        assignments_at_range =[]

        today = date.today() #takes today's date from the computer and saves him in the variable today
        end_date = today + timedelta(days=days) #calculating the date in today+days(number of days) and keeps in end_date

        #check if assignment has passed her date to submit
        for assignment in data:
            due = date.fromisoformat(assignment["due"]) #converts the text (date of today) to real date object
            if today <= due <= end_date: #checking if the due (submit date) is in the range between today and the end_turn
                assignments_at_range.append(assignment)
        
        return assignments_at_range
    
    except Exception as e:
        return f"error:{e}"
            


def add_course(name:str , lecturer:str , credits:int) -> str :
    '''gets course name , the name of the lecturer , and num of credits , returns a string with successfully or error'''
    try:
        #at first , we need to read from the file , before we are going to write him.
        with open(COURSES_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        
    
        #check if course already exists:
        for course in data:
            #if course already in data , print error message
            if course["name"]==name:
                return f"Course {name} already exists!\n"
        
        #create a new dict(json format) for the new course we want add to the courses
        new_course = {
            "name":name,
            "lecturer": lecturer,
            "credits" : credits,
        }

        #append the new course to the list 
        data.append(new_course)

        #use funstion json.dump that gets python object and convert him to open file at JSON format
        with open(COURSES_FILE,"w",encoding="utf-8") as f:
            data = json.dump(data,f,ensure_ascii=False, indent=2)
        
        return f"Course '{name}' added successfully."
    
    except Exception as e:
        return f"Error adding course: {e}"
        

def add_assignment(course_name:str , title:str , due_date:str ,weight:float) -> str :
    '''gets course name, title , his due_date and weight , returns a string with successfully or error'''
    try:
        #at first , we need to read from the file , before we are going to write him.
        with open(ASSIGNMENTS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        
        #check if assignment already exists
        for assignment in data:
            if assignment["title"]==title and assignment["course"]==course_name:
                return f"Assignment {title} already exists!\n"
        
        #create a new dict(json format) for the new assignment we want add 
        new_assignment={
            "course":course_name,
            "title":title,
            "due_date":due_date,
            "weight":weight
        }

        #append the new assignment to the assingments lists
        data.append(new_assignment)

        #use funstion json.dump that gets python object and convert him to open file at JSON format
        with open(ASSIGNMENTS_FILE,"w",encoding="utf-8") as f:
            json.dump(data,f,ensure_ascii=False, indent=2)
        
        return f"Assignment {title} added successfully!\n"
    
    except Exception as e:
        return f"Error adding assignment:{e}"



def add_note(course_name:str , note:str) -> int :
    '''gets coure name , note , and returns a 1 for confirmation'''
    try:
        # 1. Read existing notes if the file exists, otherwise start with an empty list
        if os.path.exists(NOTES_FILE):
            with open(NOTES_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
        else:
            data = []

        # 2. Create the new note dictionary and append it
        new_note = {
            "course": course_name,
            "note": note,
        }
        data.append(new_note)

        # 3. Write back to the file (creates notes.json automatically if it didn't exist)
        with open(NOTES_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        return f"Note added successfully to {course_name}!"
    
    except Exception as e:
        return f"Error adding note:{e}"


def add_course(name: str, lecturer: str, credits: int) -> str:  # was: def add_course(name:str , lecturer:str , credits:int) -> bool :
    '''gets course name, the name of the lecturer, and num of credits, returns confirmation or error message'''
    pass  # added

if __name__ == "__main__" :
    print(get_today())
    print(get_courses())
    print(get_assignments("Algorithms"))
    print(add_course("Algorithms","D.r Dganit Armon",3))
    print(add_assignment("Operating Systems","Forks and Exec","2027-01-08",3.5))
    print(get_upcoming_deadlines(30))
    print(add_note("OOP","Passed the course!\n"))

