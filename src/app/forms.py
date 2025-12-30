"""
Filename: forms.py
Title: M6_Hwk_2
Description: Automated Security Auditing in MySQL
Author: Colorado Online
Student Name: [Enter your full name here]
"""
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, validators
from wtforms.validators import DataRequired

class CategoryInputForm(FlaskForm):
    category = StringField('Category', validators=[DataRequired()])
    submit = SubmitField('Submit')