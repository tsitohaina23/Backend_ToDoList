FastAPI TodoList - Starter Kit

Un backend FastAPI +SQLite (CRUD tâches) avec architecture propre.

# Lancer 
pip install -r requirements.txt
uvicorn app.main:app --reload
Ouvrir http://127.0.0.1:8000/docs

# Structure 
app/
    main.py, database.py, models.py , schemas.py , crud.py
    routers/tasks.py
requirements.txt, readme.md, tests/test_tasks.py

