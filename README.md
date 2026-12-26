# Course Assistant Agent

סוכן AI לניהול קורסים, מטלות ותאריכי הגשה המבוסס על **LangChain** וקריאה לכלים (`@tool`).  
הסוכן מאפשר להציג קורסים ומטלות, להוסיף קורסים ומטלות חדשות, לבדוק תאריכי הגשה קרובים ולנהל הערות בקובצי JSON מקומיים.

## מבנה הפרויקט
- `agent.py` - הרצת הסוכן המלא והבדיקות.
- `manual_loop.py` - מימוש לולאת הסוכן בצורה ידנית.
- `tools.py` - הגדרת הכלים (get_today, get_courses , get_assignments ,get_upcoming_deadlines,add_course,add_assignment,add_note).
- `data/` - קבצי הנתונים המקומיים (`courses.json`, `assignments.json`, `notes.json`).
- `requirements.txt` - רשימת הספריות הנדרשות להרצה.
- `submission.pdf` - דף ההגשה הכולל תשובות,טבלאות ותיעוד .

## דרישות מוקדמות
- Python 3.10 ומעלה
- מפתח API תקף לספק ה־LLM (בקובץ `.env`)

## הוראות התקנה והרצה

1. **שיבוט הריפוזיטורי וכניסה לתיקייה:**
   ```bash
   git clone <https://github.com/AmitSegev12/course-assistant>
   cd course-assistant

2.**להרצת הסוכן**
py agent.py

3.**להרצת הלולאה הידנית**
py manual_loop.py