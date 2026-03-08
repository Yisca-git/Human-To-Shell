# Human-To-Shell

פרויקט Prompt Engineering עם Groq AI - ממיר שפה טבעית לפקודות Shell.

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
