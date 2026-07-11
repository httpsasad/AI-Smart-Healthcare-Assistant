import sqlite3
import os
from datetime import datetime
from utils.auth import hash_password, check_password

DB_PATH = os.path.join(os.path.dirname(__file__), 'database.db')

def get_connection():
    """
    Get a database connection with Row factory configured.
    """
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """
    Initialize the database and create tables if they do not exist.
    """
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = get_connection()
    try:
        cursor = conn.cursor()
        
        # Create users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                is_admin INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Create prediction_history table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS prediction_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                date_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                symptoms TEXT NOT NULL,
                predicted_disease TEXT NOT NULL,
                confidence_score REAL NOT NULL,
                risk_level TEXT NOT NULL,
                recommendations TEXT,
                FOREIGN KEY(user_id) REFERENCES users(id)
            )
        ''')
        
        # Create chat_history table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS chat_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                date_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                role TEXT NOT NULL,
                message TEXT NOT NULL,
                FOREIGN KEY(user_id) REFERENCES users(id)
            )
        ''')
        
        # Create feedback table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS feedback (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                date_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                rating INTEGER NOT NULL,
                comments TEXT,
                FOREIGN KEY(user_id) REFERENCES users(id)
            )
        ''')
        
        # Create system_logs table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS system_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                level TEXT NOT NULL,
                message TEXT NOT NULL
            )
        ''')
        
        # Create appointment_reminders table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS appointment_reminders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                doctor_name TEXT NOT NULL,
                appointment_date TEXT NOT NULL,
                appointment_time TEXT NOT NULL,
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(user_id) REFERENCES users(id)
            )
        ''')
        
        # Check if admin user exists, if not create default admin
        cursor.execute("SELECT * FROM users WHERE username = 'admin'")
        if not cursor.fetchone():
            admin_pass_hash = hash_password("admin123")
            cursor.execute(
                "INSERT INTO users (username, email, password_hash, is_admin) VALUES (?, ?, ?, ?)",
                ("admin", "admin@aihealth.com", admin_pass_hash, 1)
            )
            
        conn.commit()
    finally:
        conn.close()

def log_event(level, message):
    """
    Log a system event in the database.
    """
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO system_logs (level, message) VALUES (?, ?)", (level, message))
        conn.commit()
    except Exception as e:
        print(f"Error logging event: {e}")
    finally:
        conn.close()

# --- User Functions ---

def register_user(username, email, password):
    """
    Register a new user. Returns (True, message) on success, or (False, error_message).
    """
    conn = get_connection()
    try:
        cursor = conn.cursor()
        
        # Check if username or email already exists
        cursor.execute("SELECT id FROM users WHERE username = ?", (username,))
        if cursor.fetchone():
            return False, "Username already exists."
            
        cursor.execute("SELECT id FROM users WHERE email = ?", (email,))
        if cursor.fetchone():
            return False, "Email already registered."
            
        pass_hash = hash_password(password)
        cursor.execute(
            "INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)",
            (username, email, pass_hash)
        )
        conn.commit()
        log_event("INFO", f"New user registered: {username}")
        return True, "Registration successful."
    except Exception as e:
        log_event("ERROR", f"Failed registration for {username}: {str(e)}")
        return False, f"An error occurred: {str(e)}"
    finally:
        conn.close()

def login_user(username_or_email, password):
    """
    Authenticate a user. Returns (True, user_row) or (False, error_message).
    """
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username = ? OR email = ?", (username_or_email, username_or_email))
        user = cursor.fetchone()
        
        if user and check_password(password, user['password_hash']):
            log_event("INFO", f"User logged in: {user['username']}")
            return True, user
        else:
            log_event("WARNING", f"Failed login attempt for: {username_or_email}")
            return False, "Invalid username/email or password."
    except Exception as e:
        log_event("ERROR", f"Login error: {str(e)}")
        return False, f"An error occurred: {str(e)}"
    finally:
        conn.close()

def get_user_profile(user_id):
    """
    Retrieve user profile by ID.
    """
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT id, username, email, is_admin, created_at FROM users WHERE id = ?", (user_id,))
        user = cursor.fetchone()
        return user
    finally:
        conn.close()

# --- Prediction History Functions ---

def save_prediction(user_id, symptoms, predicted_disease, confidence_score, risk_level, recommendations):
    """
    Save disease prediction to history.
    """
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO prediction_history (user_id, symptoms, predicted_disease, confidence_score, risk_level, recommendations)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (user_id, symptoms, predicted_disease, confidence_score, risk_level, recommendations))
        conn.commit()
        log_event("INFO", f"Prediction saved for user_id {user_id}: {predicted_disease}")
        return True
    except Exception as e:
        log_event("ERROR", f"Failed to save prediction for user_id {user_id}: {str(e)}")
        return False
    finally:
        conn.close()

def get_prediction_history(user_id, limit=50):
    """
    Get prediction history for a specific user.
    """
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM prediction_history 
            WHERE user_id = ? 
            ORDER BY date_time DESC 
            LIMIT ?
        ''', (user_id, limit))
        history = [dict(row) for row in cursor.fetchall()]
        return history
    finally:
        conn.close()

# --- Chat History Functions ---

def save_chat_message(user_id, role, message):
    """
    Save a single chat message (from user or assistant).
    """
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO chat_history (user_id, role, message)
            VALUES (?, ?, ?)
        ''', (user_id, role, message))
        conn.commit()
        return True
    except Exception as e:
        log_event("ERROR", f"Failed to save chat message for user_id {user_id}: {str(e)}")
        return False
    finally:
        conn.close()

def get_chat_history(user_id, limit=100):
    """
    Retrieve chat history for a user.
    """
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute('''
            SELECT role, message, date_time FROM chat_history 
            WHERE user_id = ? 
            ORDER BY date_time ASC 
            LIMIT ?
        ''', (user_id, limit))
        history = [dict(row) for row in cursor.fetchall()]
        return history
    finally:
        conn.close()

def clear_chat_history(user_id):
    """
    Clear chat history for a user.
    """
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM chat_history WHERE user_id = ?", (user_id,))
        conn.commit()
        return True
    except Exception as e:
        log_event("ERROR", f"Failed to clear chat for user_id {user_id}: {str(e)}")
        return False
    finally:
        conn.close()

# --- Feedback Functions ---

def save_feedback(user_id, rating, comments):
    """
    Save user feedback.
    """
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO feedback (user_id, rating, comments)
            VALUES (?, ?, ?)
        ''', (user_id, rating, comments))
        conn.commit()
        log_event("INFO", f"Feedback saved for user_id {user_id}: {rating} Stars")
        return True
    except Exception as e:
        log_event("ERROR", f"Failed to save feedback for user_id {user_id}: {str(e)}")
        return False
    finally:
        conn.close()

# --- Admin Functions ---

def admin_get_all_users():
    """
    Get list of all users (admin only).
    """
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT id, username, email, is_admin, created_at FROM users ORDER BY created_at DESC")
        users = [dict(row) for row in cursor.fetchall()]
        return users
    finally:
        conn.close()

def admin_get_all_feedback():
    """
    Get all feedback with user names (admin only).
    """
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute('''
            SELECT f.id, f.user_id, u.username, f.rating, f.comments, f.date_time 
            FROM feedback f
            JOIN users u ON f.user_id = u.id
            ORDER BY f.date_time DESC
        ''')
        feedback_list = [dict(row) for row in cursor.fetchall()]
        return feedback_list
    finally:
        conn.close()

def admin_get_system_logs(limit=100):
    """
    Get recent system logs (admin only).
    """
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM system_logs ORDER BY timestamp DESC LIMIT ?", (limit,))
        logs = [dict(row) for row in cursor.fetchall()]
        return logs
    finally:
        conn.close()

# --- Appointment Reminder Functions ---

def save_reminder(user_id, doctor_name, date_str, time_str, notes):
    """
    Save an appointment reminder.
    """
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO appointment_reminders (user_id, doctor_name, appointment_date, appointment_time, notes)
            VALUES (?, ?, ?, ?, ?)
        ''', (user_id, doctor_name, date_str, time_str, notes))
        conn.commit()
        log_event("INFO", f"Appointment reminder saved for user_id {user_id} with Dr. {doctor_name}")
        return True
    except Exception as e:
        log_event("ERROR", f"Failed to save reminder for user_id {user_id}: {str(e)}")
        return False
    finally:
        conn.close()

def get_reminders(user_id):
    """
    Retrieve reminders for a user.
    """
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM appointment_reminders 
            WHERE user_id = ? 
            ORDER BY appointment_date ASC, appointment_time ASC
        ''', (user_id,))
        reminders = [dict(row) for row in cursor.fetchall()]
        return reminders
    finally:
        conn.close()

def delete_reminder(reminder_id, user_id):
    """
    Delete a specific reminder.
    """
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM appointment_reminders WHERE id = ? AND user_id = ?", (reminder_id, user_id))
        conn.commit()
        return True
    except Exception as e:
        log_event("ERROR", f"Failed to delete reminder {reminder_id} for user_id {user_id}: {str(e)}")
        return False
    finally:
        conn.close()
