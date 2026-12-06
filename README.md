# CampusHub — Smart Campus AI Assistant

A beginner-friendly campus productivity web app built with Python and Streamlit.

## Features
- Dashboard with assignment and announcement summaries
- Weekly timetable (illustrative demo entries)
- Assignment tracker: add, update status and delete
- Local announcements manager
- FAQs and sample campus events
- Campus Assistant using TF-IDF similarity to retrieve a matching FAQ
- SQLite storage for assignments and announcements

## Important data note
This is an independent student prototype. It does **not** connect to VIT-AP or any university portal, account, internal database or live notice system. Timetable, FAQ and event content includes sample/demo entries. Verify and replace it before presenting it as factual.

## Run on macOS
1. Extract this ZIP.
2. Open the `campushub_complete_project` folder in VS Code.
3. Select **Terminal → New Terminal**.
4. Run these commands one at a time:

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

5. Open `http://localhost:8501` in your browser.

## Stop and restart
Press `Control + C` in the terminal to stop the app. To restart, activate the environment if needed (`source venv/bin/activate`) and run `streamlit run app.py`.

## Troubleshooting
- If `cd` cannot find the folder, open the project folder in VS Code and create a new terminal there.
- If `streamlit` is not found, activate `venv` and run `pip install -r requirements.txt`.
- If port 8501 is busy, use `streamlit run app.py --server.port 8502`, then open `http://localhost:8502`.

## Structure
```text
campushub_complete_project/
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
├── database/
│   ├── __init__.py
│   └── db.py
├── utils/
│   ├── __init__.py
│   ├── data.py
│   └── assistant.py
└── tests/
    └── test_assistant.py
```
`campus.db` is created automatically the first time the app runs and is intentionally excluded from Git.

## Technology
Python, Streamlit, SQLite, Pandas and scikit-learn.

## How the assistant works
The assistant compares the user's question with FAQ questions using TF-IDF vectors and cosine similarity, then returns the closest stored answer. This is information retrieval, not a generative LLM. A future version could add retrieval-augmented generation over approved university PDFs with source/page citations and access controls.

## Future improvements
1. Replace demo timetable and events with verified information you are authorized to use.
2. Add PDF ingestion and retrieval with source/page citations.
3. Add authentication and roles for multi-user use.
4. Add tests and deploy securely.
5. If adding an external LLM, store API keys in environment variables and never commit `.env`.
