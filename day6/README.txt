PYTHON INTERNSHIP TASKS
=======================

This folder contains separate programs for Tasks 1-7 and a modular chatbot
project that includes the argparse stretch task.

REQUIREMENTS
------------
Python 3.8 or newer.
Only Task 5 and the modular chatbot need python-dotenv.

Install dependency:
    pip install -r requirements.txt

TASKS
-----
Task 1: python task1_chat_history.py
Task 2: python task2_students.py
       Edit students.csv or use the sample records supplied.
       Creates report.csv.
Task 3: python task3_invalid_marks.py
Task 5: Copy .env.example to .env, edit BOT_NAME, then run:
       python task5_env.py
Task 6: python task6_logging.py
       Errors and events are written to app.log.
Task 7: python task7_expense_tracker.py

TASK 4 - MODULAR CHATBOT
------------------------
The chatbot_project folder contains:
    bot.py       Reply-generation logic
    storage.py   JSON history loading and saving
    utils.py     Environment configuration
    main.py      Program entry point

Run from inside chatbot_project:
    pip install -r requirements.txt
    Copy .env.example to .env and edit BOT_NAME if desired.
    python main.py
    python main.py --name "Study Bot"
    python main.py --name "Study Bot" --history-file my_history.json

STRETCH TASK
------------
The --name and --history-file command-line arguments are implemented in
chatbot_project/main.py using argparse.

IMPORTANT
---------
Do not commit your real .env file to GitHub. Commit .env.example instead.
The sample students.csv is included so Task 2 can be run immediately.
