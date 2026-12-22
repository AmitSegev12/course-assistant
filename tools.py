from datetime import date  # was: #from datatime import data
from pathlib import Path  # was: from pathlib import path
import json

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


def get_upcoming_deadlines(days: int) -> list | str:  # was: def get_upcoming_deadlines(days:int) -> list :
    '''gets amount of days, and returns a list of the assignments that their deadline is within those days'''
    pass  # added


def add_course(name: str, lecturer: str, credits: int) -> str:  # was: def add_course(name:str , lecturer:str , credits:int) -> bool :
    '''gets course name, the name of the lecturer, and num of credits, returns confirmation or error message'''
    pass  # added


def add_assignment(course_name: str, title: str, due_date: str, weight: float) -> str:  # was: def add_assignment(course_name:str , title:str , due_date:str ,weight:float) -> bool :
    '''gets course name, title, due_date and weight, returns confirmation or error message'''
    pass  # added


def add_note(course_name: str, note: str) -> str:  # was: def add_note(course_name:str , note:str) -> int :
    '''gets course name, note, and returns a confirmation message'''
    pass  # added


if __name__ == "__main__":  # was: if __name__ == "main" :
    print("Today:", get_today())
    print("Courses:", get_courses())