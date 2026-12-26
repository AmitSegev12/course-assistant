from langchain_core.tools import tool
from datetime import date,timedelta
from pathlib import Path
import json
import os

#הגדרת הנתיב לקבצי הנתונים שנבנה ביחס למיקום הקובץ
DATA_DIR = Path(__file__).parent / "data"
COURSES_FILE = DATA_DIR / "courses.json"
ASSIGNMENTS_FILE = DATA_DIR / "assignments.json"
NOTES_FILE = "data/notes.json"

@tool
def get_today() -> str :
    '''returns the date of today like YYYY-MM-DD,use this tool when you want to know what the date is today'''
    return date.today().isoformat()

@tool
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

@tool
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


@tool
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
            

@tool
def add_course(name: str, lecturer: str, credits: int) -> str:
    """Add a new course to courses.json. Use when the user asks to add a course."""
    try:
        with open(COURSES_FILE, "r", encoding="utf-8") as f:
            courses = json.load(f)

        #-------------------4.2--------------------------
        # Reject duplicate course (exact match)
        for course in courses:
            if course["name"] == name:
                return f"Error: Course '{name}' already exists."
        #-------------------4.2--------------------------

        courses.append({"name": name, "lecturer": lecturer, "credits": credits})
        with open(COURSES_FILE, "w", encoding="utf-8") as f:
            json.dump(courses, f, ensure_ascii=False, indent=2)

        return f"Course '{name}' added successfully."
    except Exception as e:
        return f"Error adding course: {e}"
        

@tool
def add_assignment(course_name: str, title: str, due_date: str, weight: float) -> str:
    """Add a new assignment to an existing course. Use when the user asks to add an assignment.due_date must be in YYYY-MM-DD format."""
    try:
        #-------------------4.2--------------------------
        # 1. Verify course exists (exact match, no fuzzy/partial matching)
        with open(COURSES_FILE, "r", encoding="utf-8") as f:
            courses = json.load(f)

        if not any(course["name"] == course_name for course in courses):
            return f"Error: Course '{course_name}' does not exist. Cannot add assignment."
        #-------------------4.2--------------------------

        # 2. Load existing assignments
        with open(ASSIGNMENTS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)

        # Check if assignment already exists
        for assignment in data:
            if assignment["title"] == title and assignment["course"] == course_name:
                return f"Assignment '{title}' already exists in course '{course_name}'."

        new_assignment = {
            "course": course_name,
            "title": title,
            "due": due_date,  
            "weight": weight
        }
        data.append(new_assignment)

        with open(ASSIGNMENTS_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        return f"Assignment '{title}' added to '{course_name}' successfully."
    except Exception as e:
        return f"Error adding assignment: {e}"
    
@tool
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



if __name__ == "__main__" :
    print(get_today())
    print(get_courses())
    print(get_assignments("Algorithms"))
    print(add_course("Algorithms","D.r Dganit Armon",3))
    print(add_assignment("Operating Systems","Forks and Exec","2027-01-08",3.5))
    print(get_upcoming_deadlines(30))
    print(add_note("OOP","Passed the course!\n"))

