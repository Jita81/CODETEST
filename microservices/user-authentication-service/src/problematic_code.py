"""
Problematic Code Examples

This file contains intentional security and quality issues
that should be detected by our AI Code Review and quality feedback system.
"""

import os
import sqlite3
import hashlib
import json

# SECURITY ISSUE: Hardcoded credentials
DATABASE_PASSWORD = "admin123"
API_KEY = "sk-12345-secret-key"

# SECURITY ISSUE: SQL Injection vulnerability
def get_user_by_email(email):
    """Get user by email - VULNERABLE TO SQL INJECTION."""
    connection = sqlite3.connect('users.db')
    cursor = connection.cursor()
    
    # PROBLEM: Direct string concatenation allows SQL injection
    query = f"SELECT * FROM users WHERE email = '{email}'"
    cursor.execute(query)
    
    result = cursor.fetchone()
    connection.close()
    return result

# SECURITY ISSUE: Weak password hashing
def hash_password_weak(password):
    """Hash password using weak MD5 - SECURITY VULNERABILITY."""
    # PROBLEM: MD5 is cryptographically broken
    return hashlib.md5(password.encode()).hexdigest()

# SECURITY ISSUE: Information disclosure
def authenticate_user_verbose(email, password):
    """Authenticate user with verbose error messages - INFORMATION DISCLOSURE."""
    user = get_user_by_email(email)
    
    if not user:
        # PROBLEM: Reveals if user exists
        return {"success": False, "error": "User with this email does not exist"}
    
    if user['password'] != hash_password_weak(password):
        # PROBLEM: Reveals password is wrong (user exists)
        return {"success": False, "error": "Incorrect password for this user"}
    
    return {"success": True, "user": user}

# SECURITY ISSUE: No input validation
def update_user_profile(user_id, data):
    """Update user profile without validation - VULNERABLE."""
    connection = sqlite3.connect('users.db')
    cursor = connection.cursor()
    
    # PROBLEM: No input validation or sanitization
    for field, value in data.items():
        query = f"UPDATE users SET {field} = '{value}' WHERE id = {user_id}"
        cursor.execute(query)
    
    connection.commit()
    connection.close()

# PERFORMANCE ISSUE: Inefficient database queries
def get_all_user_data():
    """Get all user data inefficiently - PERFORMANCE ISSUE."""
    users = []
    connection = sqlite3.connect('users.db')
    cursor = connection.cursor()
    
    # PROBLEM: N+1 query problem
    cursor.execute("SELECT id FROM users")
    user_ids = cursor.fetchall()
    
    for user_id in user_ids:
        # PROBLEM: Individual query for each user
        cursor.execute(f"SELECT * FROM users WHERE id = {user_id[0]}")
        user = cursor.fetchone()
        
        # PROBLEM: Another query for each user's profile
        cursor.execute(f"SELECT * FROM user_profiles WHERE user_id = {user_id[0]}")
        profile = cursor.fetchone()
        
        users.append({"user": user, "profile": profile})
    
    connection.close()
    return users

# SECURITY ISSUE: Insecure random token generation
def generate_reset_token():
    """Generate password reset token - WEAK RANDOMNESS."""
    import random
    import string
    
    # PROBLEM: Using weak random generator for security-critical token
    return ''.join(random.choice(string.ascii_letters) for _ in range(10))

# SECURITY ISSUE: Logging sensitive data
def log_user_activity(user_id, action, details):
    """Log user activity - LOGS SENSITIVE DATA."""
    import logging
    
    logger = logging.getLogger(__name__)
    
    # PROBLEM: Logging potentially sensitive information
    logger.info(f"User {user_id} performed {action}: {details}")
    
    # PROBLEM: Writing sensitive data to file
    with open('user_activity.log', 'a') as f:
        f.write(f"{user_id},{action},{json.dumps(details)}\n")

# QUALITY ISSUE: Poor error handling
def process_payment(amount, card_number):
    """Process payment - POOR ERROR HANDLING."""
    try:
        # PROBLEM: Overly broad exception handling
        result = charge_card(card_number, amount)
        return result
    except:
        # PROBLEM: Catching all exceptions without specificity
        # PROBLEM: Not logging the actual error
        return {"error": "Something went wrong"}

def charge_card(card_number, amount):
    """Mock payment processing."""
    if len(card_number) != 16:
        raise ValueError("Invalid card number")
    return {"status": "success", "transaction_id": "12345"}

# SECURITY ISSUE: Command injection vulnerability
def backup_database(backup_name):
    """Backup database - COMMAND INJECTION VULNERABILITY."""
    import subprocess
    
    # PROBLEM: User input directly in shell command
    command = f"pg_dump mydb > backups/{backup_name}.sql"
    subprocess.run(command, shell=True)

# QUALITY ISSUE: Resource leak
def read_large_file(filename):
    """Read large file - RESOURCE LEAK."""
    # PROBLEM: File handle not properly closed
    file = open(filename, 'r')
    content = file.read()
    
    # File is never closed - resource leak
    return content

# PERFORMANCE ISSUE: Inefficient algorithm
def find_user_inefficient(users, target_email):
    """Find user in list - INEFFICIENT ALGORITHM."""
    # PROBLEM: O(n) linear search when could use hash table
    for user in users:
        if user['email'] == target_email:
            return user
    return None

# SECURITY ISSUE: XML External Entity (XXE) vulnerability
def parse_xml_unsafe(xml_data):
    """Parse XML data - XXE VULNERABILITY."""
    import xml.etree.ElementTree as ET
    
    # PROBLEM: XML parser vulnerable to XXE attacks
    root = ET.fromstring(xml_data)
    return root

# QUALITY ISSUE: Magic numbers and unclear code
def calculate_user_score(user):
    """Calculate user score - UNCLEAR CODE WITH MAGIC NUMBERS."""
    score = 0
    
    # PROBLEM: Magic numbers without explanation
    if user['login_count'] > 50:
        score += 25
    
    if user['days_since_signup'] < 7:
        score -= 10
    
    # PROBLEM: Complex calculation without comments
    score = score * 1.5 + (user['posts'] / 3.7) - user['reports'] * 2.1
    
    return score

# SECURITY ISSUE: Insecure deserialization
def load_user_preferences(data):
    """Load user preferences - INSECURE DESERIALIZATION."""
    import pickle
    
    # PROBLEM: Pickle can execute arbitrary code
    preferences = pickle.loads(data)
    return preferences

# PERFORMANCE ISSUE: Memory inefficient
def process_large_dataset(data):
    """Process large dataset - MEMORY INEFFICIENT."""
    # PROBLEM: Loading entire dataset into memory
    processed_data = []
    
    for item in data:
        # PROBLEM: Creating new objects unnecessarily
        processed_item = {
            'id': item['id'],
            'name': item['name'].upper(),
            'email': item['email'].lower(),
            'processed_at': str(datetime.now())
        }
        processed_data.append(processed_item)
    
    return processed_data

# SECURITY ISSUE: Directory traversal vulnerability
def serve_user_file(user_id, filename):
    """Serve user file - DIRECTORY TRAVERSAL VULNERABILITY."""
    # PROBLEM: No path validation allows directory traversal
    file_path = f"user_files/{user_id}/{filename}"
    
    with open(file_path, 'rb') as f:
        return f.read()

# Missing import
from datetime import datetime
