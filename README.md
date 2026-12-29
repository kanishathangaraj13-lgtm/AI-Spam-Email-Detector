AI Spam Email Detector

An intelligent Machine Learning-based web application that detects whether an email message is SPAM or HAM (Genuine Email). The application uses Python, Flask, Scikit-learn, and MySQL to provide email classification and maintain detection history.

🌐 Live Website

Try the application here:

https://ai-spam-email-detector-production.up.railway.app

📌 GitHub Repository

https://github.com/kanishathangaraj13-lgtm/AI-Spam-Email-Detector

---

📖 Project Description

Email spam is one of the common problems in digital communication. Spam emails may contain unwanted advertisements, fraudulent offers, phishing attempts, and suspicious links.

This project uses Machine Learning techniques to automatically classify email messages into two categories:

- SPAM: Unwanted or suspicious email messages.
- HAM: Genuine or legitimate email messages.

Users can enter an email message into the web application and receive a prediction along with an estimated spam probability.

The application also stores recent detection records in a MySQL database.

🎯 Objectives

- To identify spam and genuine email messages automatically.
- To apply Machine Learning for email classification.
- To provide a simple and user-friendly web interface.
- To display spam prediction results and probability.
- To store email detection history using MySQL.
- To deploy the application online for public access.

✨ Features

1. Email Classification: Detects spam and genuine email messages.
2. Machine Learning Prediction: Uses a trained ML model for classification.
3. Spam Probability: Displays the estimated probability of spam.
4. Detection History: Stores and displays previous detection records.
5. MySQL Database: Maintains detection history.
6. Web Interface: Simple and responsive interface.
7. Online Deployment: Accessible through a public Railway URL.

🛠️ Technologies Used

Technology| Purpose
Python| Backend programming
Flask| Web application framework
Scikit-learn| Machine Learning
Pandas| Data processing
Joblib| Model loading
MySQL| Database management
HTML| Web page structure
CSS| Web page styling
JavaScript| Frontend interactions
Git and GitHub| Version control
Railway| Cloud deployment

⚙️ System Architecture

The application follows this workflow:

1. User enters an email message.
2. Flask receives the email text.
3. The trained Machine Learning model processes the message.
4. The model predicts whether the message is SPAM or HAM.
5. The application calculates the estimated spam probability.
6. The result is displayed on the website.
7. The prediction is stored in the MySQL database.
8. Previous detection records are displayed in the history section.

📂 Project Structure

AI-Spam-Email-Detector/
│
├── ai_spam_email_detection/
│   ├── app.py
│   ├── db.py
│   ├── templates/
│   │   └── index.html
│   ├── static/
│   │   ├── css/
│   │   └── js/
│   └── model/
│
├── requirements.txt
├── README.md
└── .gitignore

Note: The structure above illustrates the main application files. Actual folders and model filenames may vary.

💻 Installation and Setup

Step 1: Clone the repository

git clone https://github.com/kanishathangaraj13-lgtm/AI-Spam-Email-Detector.git

Step 2: Navigate to the project folder

cd AI-Spam-Email-Detector

Step 3: Create a virtual environment

python -m venv venv

Step 4: Activate the virtual environment

For Windows:

venv\Scripts\activate

Step 5: Install dependencies

pip install -r requirements.txt

Step 6: Configure MySQL

- Install and start MySQL Server.
- Configure the database connection using the project's environment variables.
- Make sure the database credentials are correct.

Step 7: Run the application

Navigate to the application folder and execute:

python app.py

Step 8: Open the application

Visit:

http://127.0.0.1:5000

🧪 Testing

The application can be tested using the following sample messages.

Test Case 1: Spam Email

Congratulations! You have won ₹10,00,000
in a lucky draw! Claim your prize now.
Click this link immediately to receive your money.

Expected output: SPAM

Test Case 2: Genuine Email

Hello, I hope you are doing well.
Please find the meeting schedule attached.
Let me know if you have any questions.
Thank you.

Expected output: HAM

☁️ Deployment

The application is deployed using Railway.

Deployment platform: Railway

Live URL:

https://ai-spam-email-detector-production.up.railway.app

Database: MySQL

The deployed application allows users to access the email detection system through a web browser without installing the application locally.

🔐 Security Considerations

- Database credentials should be stored in environment variables.
- Sensitive configuration files should not be uploaded to GitHub.
- The application should validate user input.
- Production deployments should use secure configuration settings.

🚀 Future Enhancements

- Email attachment analysis.
- Advanced phishing email detection.
- Improved Machine Learning accuracy.
- User authentication and account management.
- Email sender reputation analysis.
- More detailed detection reports.
- Enhanced dashboard and analytics.

🎓 Conclusion

The AI Spam Email Detector demonstrates how Machine Learning can be used to identify unwanted email messages automatically.

By combining Python, Flask, Scikit-learn, and MySQL, this project provides a web-based solution for email classification, spam probability estimation, and detection history management.

The application is deployed online using Railway and can be accessed through its public website.

---

Project Name: AI Spam Email Detector

Developed Using: Python, Flask, Scikit-learn, and MySQL

Deployment: Railway

Live Website: https://ai-spam-email-detector-production.up.railway.app

GitHub: https://github.com/kanishathangaraj13-lgtm/AI-Spam-Email-Detector
