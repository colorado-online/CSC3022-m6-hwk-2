"""
Filename: routes.py
Title: M6_Hwk_2
Description: Automated Security Auditing in MySQL
Author: Colorado Online
Student Name: [Enter your full name here]
"""
from app import app, get_conn
from flask import render_template, redirect, url_for, request
from app.forms import CategoryInputForm

@app.route('/products', methods=['GET','POST'])
def list_products():
    form = CategoryInputForm()
    if form.validate_on_submit(): 
        category = form.category.data
        conn = get_conn()
        cursor = conn.cursor()
        sql = f"SELECT id, name, category FROM products WHERE category = '{category}'"
        cursor.execute(sql)
        products = cursor.fetchall()
        if products: 
            return render_template('products.html', products=products)
        return "<p>❌ Invalid category.</p>"
    return render_template('category_input.html', form=form)
