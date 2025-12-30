"""
Filename: __init__.py
Title: M6_Hwk_2
Description: Automated Security Auditing in MySQL
Author: Colorado Online
Student Name: [Enter your full name here]
"""
from flask import Flask, g
import mysql.connector
from configparser import ConfigParser

def get_conn(): 
    with app.app_context():
        if 'conn' not in g:
            parser = ConfigParser()
            parser.read('db.ini')
            db_config = {
                'host': parser.get('mysql', 'host'),
                'user': parser.get('mysql', 'user'),
                'password': parser.get('mysql', 'password'),
                'database': parser.get('mysql', 'database'),
                'port': parser.getint('mysql', 'port', fallback=3306)
            }
            g.conn = mysql.connector.connect(**db_config)
        return g.conn

app = Flask("Products App")

# note that CSRF had to be disable for SQLMap to run!
app.config['WTF_CSRF_ENABLED'] = False

# consider using an ENVIRONMENT VARIABLE to improve security
app.secret_key = 'you-will-never-guess'

from app import routes