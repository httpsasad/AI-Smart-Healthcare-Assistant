import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.auth import hash_password, check_password

def test_hash_password():
    password = "secretpassword123"
    hashed = hash_password(password)
    assert hashed != password
    assert check_password(password, hashed) is True

def test_invalid_password():
    password = "secretpassword123"
    hashed = hash_password(password)
    assert check_password("wrongpassword", hashed) is False
