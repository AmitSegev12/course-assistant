# Course Assistant Agent

עוזר קורסים חכם לניהול קורסים,מטלות,תאריכי הגשה והערות בקבצי JSON מקומיים.
הפרויקט מבוסס על סוכן AI שנבנה עם **LangChain** ומתקשר עם **MCP** , וניתן לעבוד מולו ישירות גם על **Claude Desktop** על אותם נתונים.

## מבנה הפרויקט
- `agent.py` - הסוכן המקומי שמתחבר לשרת הMCP.
- `discover_tools.py`- גילוי והצגת הכלים הזמינים משרת הMCP.
- `mcp_loop.py` - מימוש לולאת הסוכן מול שרת הMCP
- `mcp_server.py`- שרת הMCP שחושף ומריץ את הכלים מול קובצי הJSON.
- `data/` - קבצי הנתונים המקומיים (`courses.json`, `assignments.json`, `notes.json`).
- `screenshots/` - צילומי מסך המתעדים את ההרצה עם Claude Desktop.
- `requirements.txt` - רשימת הספריות הנדרשות להרצה.
- `submission2.pdf` - דף ההגשה הכולל תשובות,טבלאות ותיעוד .

## דרישות מוקדמות
- Python 3.10 ומעלה
- מפתח API תקף לספק ה־LLM (בקובץ `.env`)
- התקנת Claude Desktop (לשימוש בכלים מתוך Claude)

## הוראות התקנה והרצה

1. **שיבוט הריפוזיטורי וכניסה לתיקייה:**
   ```bash
   git clone https://github.com/AmitSegev12/course-assistant
   cd course-assistant
   ```

2. **הקמת סביבה וירטואלית והתקנת תלויות:**
   ```powershell
   py -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **הגדרת משתני סביבה:**  
   צרו קובץ `.env` בתיקיית השורש של הפרויקט והוסיפו בו את מפתח ה-API לספק ה-LLM.

4. **הרצת הסוכן המקומי:**
   ```powershell
   py agent.py
   ```
