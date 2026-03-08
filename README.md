# Human-To-Shell

פרויקט Prompt Engineering עם Groq AI - ממיר שפה טבעית לפקודות Shell.

## תיאור הפרויקט

הפרויקט מאפשר לך לתקשר עם המחשב בשפה טבעית ולקבל פקודות Shell מדויקות. במקום לזכור תחביר מסובך של פקודות, פשוט תאר מה אתה רוצה לעשות והמערכת תמיר את זה לפקודה המתאימה.

**דוגמאות שימוש:**
- "הצג לי את כל הקבצים בתיקייה" → `ls -la`
- "מצא קבצים שמסתיימים ב-py" → `find . -name "*.py"`
- "מחק קבצים ישנים מלפני שבוע" → `find . -mtime +7 -delete`

הפרויקט כולל 3 רמות של Prompt Engineering:
- **Level 1** - Prompt בסיסי
- **Level 2** - Prompt משופר עם דוגמאות
- **Level 3** - Prompt מתקדם עם הנחיות מפורטות

## התקנה

```bash
pip install -r requirements.txt
```

או עם uv:
```bash
uv sync
```

## הגדרה

1. צור קובץ `.env` בתיקיית הפרויקט:
```
GROQ_API_KEY=your_api_key_here
```

2. קבל API Key מ-[Groq Console](https://console.groq.com/keys)

## הרצה

```bash
python main.py
```

הממשק יפתח בדפדפן ב-http://localhost:7860

## מבנה הפרויקט

- `main.py` - קוד ראשי עם ממשק Gradio
- `level1.md` - Prompt Engineering רמה 1
- `level2.md` - Prompt Engineering רמה 2
- `level3.md` - Prompt Engineering רמה 3
- `.env` - משתני סביבה (לא נכלל ב-Git)

## טכנולוגיות

- Python 3.13+
- Groq API (llama-3.1-8b-instant)
- Gradio
- python-dotenv
