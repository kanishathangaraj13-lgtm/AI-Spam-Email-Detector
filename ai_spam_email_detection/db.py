import os
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv

load_dotenv()

def get_connection(include_database=True):
    config = {
        "host": os.getenv("DB_HOST", "localhost"),
        "port": int(os.getenv("DB_PORT", "3306")),
        "user": os.getenv("DB_USER", "root"),
        "password": os.getenv("DB_PASSWORD", ""),
    }
    if include_database:
        config["database"] = os.getenv("DB_NAME", "spam_detection_db")
    return mysql.connector.connect(**config)

def initialize_database():
    """Create the database and history table if they do not already exist."""
    db_name = os.getenv("DB_NAME", "spam_detection_db")
    if not db_name.replace("_", "").isalnum():
        raise ValueError("DB_NAME may contain only letters, numbers, and underscores.")

    connection = get_connection(include_database=False)
    cursor = connection.cursor()
    cursor.execute(
        f"CREATE DATABASE IF NOT EXISTS `{db_name}` "
        "CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
    )
    cursor.close()
    connection.close()

    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS email_history (
            id INT AUTO_INCREMENT PRIMARY KEY,
            email_text TEXT NOT NULL,
            prediction VARCHAR(20) NOT NULL,
            spam_probability DECIMAL(6, 2) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    connection.commit()
    cursor.close()
    connection.close()

def save_prediction(email_text, prediction, spam_probability):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        """INSERT INTO email_history
           (email_text, prediction, spam_probability)
           VALUES (%s, %s, %s)""",
        (email_text, prediction, round(float(spam_probability), 2))
    )
    connection.commit()
    cursor.close()
    connection.close()

def get_recent_history(limit=10):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute(
        """SELECT id, email_text, prediction, spam_probability, created_at
           FROM email_history ORDER BY created_at DESC LIMIT %s""",
        (limit,)
    )
    rows = cursor.fetchall()
    cursor.close()
    connection.close()
    return rows

