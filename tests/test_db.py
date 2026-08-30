import sys
import os
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import database.db_manager as db

@pytest.fixture(scope="module", autouse=True)
def setup_database():
    db.init_db()

def test_user_registration_and_login():
    test_user = "pytest_user_99"
    test_email = "pytest_99@example.com"
    test_pass = "password123"

    # Register
    success, msg = db.register_user(test_user, test_email, test_pass)
    assert success is True or "already exists" in msg

    # Login
    login_success, user = db.login_user(test_user, test_pass)
    assert login_success is True
    assert user['username'] == test_user

def test_appointment_reminders():
    # Login admin
    login_success, user = db.login_user("admin", "admin123")
    assert login_success is True
    user_id = user['id']

    # Save reminder
    saved = db.save_reminder(user_id, "Test Doctor", "2026-12-01", "10:00", "Annual checkup")
    assert saved is True

    # Retrieve reminders
    reminders = db.get_reminders(user_id)
    assert len(reminders) > 0
    target_rem = [r for r in reminders if r['doctor_name'] == "Test Doctor"]
    assert len(target_rem) > 0

    # Delete reminder
    rem_id = target_rem[0]['id']
    deleted = db.delete_reminder(rem_id, user_id)
    assert deleted is True
