"""Database management"""

import sqlite3
import os
from config import DATABASE_PATH
import logging

logger = logging.getLogger(__name__)

def get_db_connection():
    """Get database connection"""
    os.makedirs(os.path.dirname(DATABASE_PATH), exist_ok=True)
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_database():
    """Initialize database tables"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            telegram_id INTEGER UNIQUE,
            username TEXT,
            first_name TEXT,
            last_name TEXT,
            balance REAL DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Deposits table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS deposits (
            id INTEGER PRIMARY KEY,
            user_id INTEGER,
            amount REAL,
            status TEXT DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    ''')
    
    # Claims table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS claims (
            id INTEGER PRIMARY KEY,
            user_id INTEGER,
            item TEXT,
            quantity INTEGER,
            status TEXT DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    ''')
    
    # Tokens table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tokens (
            id INTEGER PRIMARY KEY,
            user_id INTEGER,
            customer_id TEXT,
            quantity INTEGER,
            status TEXT DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    ''')
    
    conn.commit()
    conn.close()
    logger.info('Database initialized')

def add_user(telegram_id, username, first_name, last_name=''):
    """Add new user"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            INSERT OR IGNORE INTO users 
            (telegram_id, username, first_name, last_name)
            VALUES (?, ?, ?, ?)
        ''', (telegram_id, username, first_name, last_name))
        conn.commit()
        logger.info(f'User {telegram_id} added')
    except Exception as e:
        logger.error(f'Error adding user: {e}')
    finally:
        conn.close()

def add_deposit_request(user_id, amount):
    """Add deposit request"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            INSERT INTO deposits (user_id, amount, status)
            VALUES (?, ?, ?)
        ''', (user_id, amount, 'pending'))
        conn.commit()
        logger.info(f'Deposit request added for user {user_id}')
    except Exception as e:
        logger.error(f'Error adding deposit: {e}')
    finally:
        conn.close()

def get_user_rewards(user_id):
    """Get user rewards"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('SELECT * FROM claims WHERE user_id = ?', (user_id,))
        rewards = cursor.fetchall()
        return rewards
    except Exception as e:
        logger.error(f'Error getting rewards: {e}')
        return []
    finally:
        conn.close()

def get_user_tokens(user_id):
    """Get user tokens"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('SELECT * FROM tokens WHERE user_id = ?', (user_id,))
        tokens = cursor.fetchall()
        return tokens
    except Exception as e:
        logger.error(f'Error getting tokens: {e}')
        return []
    finally:
        conn.close()

def add_claim_request(user_id, item, quantity):
    """Add claim request"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            INSERT INTO claims (user_id, item, quantity, status)
            VALUES (?, ?, ?, ?)
        ''', (user_id, item, quantity, 'pending'))
        conn.commit()
        logger.info(f'Claim request added for user {user_id}')
    except Exception as e:
        logger.error(f'Error adding claim: {e}')
    finally:
        conn.close()

def add_token_request(user_id, customer_id, quantity):
    """Add token request"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            INSERT INTO tokens (user_id, customer_id, quantity, status)
            VALUES (?, ?, ?, ?)
        ''', (user_id, customer_id, quantity, 'pending'))
        conn.commit()
        logger.info(f'Token request added for user {user_id}')
    except Exception as e:
        logger.error(f'Error adding token: {e}')
    finally:
        conn.close()
