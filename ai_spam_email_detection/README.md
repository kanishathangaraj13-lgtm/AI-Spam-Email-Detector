# AI-Based Spam Email Detection System

A beginner-friendly web project using Python, Flask, TF-IDF, Multinomial Naive Bayes, and MySQL.

## 1. What this project does

1. Accepts an email message in a web page.
2. Converts the message into numerical text features using TF-IDF.
3. Uses a Naive Bayes machine-learning model to predict `spam` or `ham` (genuine).
4. Saves the prediction and estimated spam probability in MySQL.
5. Displays the latest detection history.

**Important:** The included `dataset/emails.csv` is a tiny teaching/demo dataset so the project can run immediately. Its predictions are not reliable enough for real email security. For a serious project, replace it with a larger, properly licensed and representative dataset, then retrain and evaluate the model. The displayed probability is a model score, not a guarantee that an email is safe.

## 2. Requirements

- Windows 10/11
- Python 3.10 or newer
- MySQL Server (and optionally MySQL Workbench)
- VS Code or Antigravity IDE
- Internet connection for installing Python packages

## 3. Create the MySQL database user details

1. Start **MySQL80** from Windows Services, or start MySQL Server using your installed MySQL service.
2. Remember the MySQL username and password you created during installation. Commonly the username is `root`.
3. In this project folder, copy `.env.example` and rename the copy to `.env`.
4. Open `.env` and enter your own MySQL password after `DB_PASSWORD=`. Do not add quotes. Keep `DB_HOST=localhost` and `DB_PORT=3306` unless your setup is different.
5. The app creates the database and table automatically when it starts. The MySQL account must have permission to create a database and tables.

Example:
```
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_actual_password
DB_NAME=spam_detection_db
FLASK_SECRET_KEY=use-a-long-random-value
```

Never upload `.env` to GitHub. It contains your database password.

## 4. Open the project folder

Extract the ZIP file. In VS Code/Antigravity choose **File → Open Folder** and select `ai_spam_email_detection`.

Open a terminal inside the project folder:
- VS Code: **Terminal → New Terminal**
- Antigravity: open its Terminal panel and make sure the current directory is this project folder.

## 5. Create and activate a Python virtual environment (Windows)

Run these commands one at a time:

```
python -m venv venv
venv\Scripts\activate
```

If PowerShell blocks activation, use Command Prompt in the IDE terminal, or run:
```
venv\Scripts\activate.bat
```

## 6. Install the libraries

```
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 7. Train the AI model

```
python train_model.py
```

You should see training/testing counts, a small test report, and a message saying the model was saved in `models/spam_model.joblib`.

Run this again whenever you replace or update `dataset/emails.csv`.

CSV format:
```
text,label
"Your message text here",spam
"Your normal message here",ham
```
Use only `spam` and `ham` labels. Keep the two classes reasonably balanced.

## 8. Start the web application

First make sure MySQL Server is running and your `.env` details are correct. Then run:

```
python app.py
```

Open this address in Chrome:
```
http://127.0.0.1:5000
```

Paste an email message and click **Check email**. The result and recent history will appear on the page.

To stop the server, click the terminal and press `Ctrl + C`.

## 9. Project folder structure

```
ai_spam_email_detection/
│   app.py
│   db.py
│   train_model.py
│   requirements.txt
│   .env.example
│   .gitignore
│   README.md
│
├── dataset/
│   └── emails.csv
├── models/
│   └── spam_model.joblib       (created after training)
├── static/
│   └── style.css
└── templates/
    └── index.html
```

## 10. Common errors

- **`python` is not recognized:** install Python and select “Add Python to PATH”, then reopen the terminal.
- **`ModuleNotFoundError`:** activate `venv` and run `pip install -r requirements.txt`.
- **MySQL connection refused / error 2003:** start the MySQL Server service and check host/port.
- **Access denied / error 1045:** correct `DB_USER` and `DB_PASSWORD` in `.env`.
- **Model missing:** run `python train_model.py` before `python app.py`.
- **Port 5000 in use:** close the other app using that port, or change the last line in `app.py` to `app.run(debug=True, port=5001)` and open `http://127.0.0.1:5001`.

## 11. Suggested project explanation for a college presentation

**Title:** AI-Based Spam Email Detection System

**Problem:** Unwanted and fraudulent email messages can waste time and may trick people into sharing information.

**Solution:** This project uses Natural Language Processing (NLP) and a supervised Machine Learning classifier to categorize an entered email message as spam or genuine.

**Algorithm:** Multinomial Naive Bayes.

**Text representation:** TF-IDF (Term Frequency–Inverse Document Frequency).

**Frontend:** HTML and CSS.

**Backend:** Python Flask.

**Database:** MySQL stores the message, predicted category, spam probability, and timestamp.

**Future enhancements:** Larger datasets, sender/domain analysis, phishing URL checks, user login, model comparison, and integration with an email provider after appropriate security and privacy review.
