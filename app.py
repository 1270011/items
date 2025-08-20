from flask import Flask, render_template, request, jsonify, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from datetime import datetime, date
from dateutil.relativedelta import relativedelta
import json
import os
from config import config

# Get configuration based on environment
config_name = os.environ.get('FLASK_ENV', 'development')
app = Flask(__name__)
app.config.from_object(config[config_name])

db = SQLAlchemy(app)
CORS(app)

# Database Models
class ExpenseItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    order_date = db.Column(db.Date, nullable=False)
    is_recurring = db.Column(db.Boolean, default=False)
    person_a_percent = db.Column(db.Float, default=50.0)
    person_b_percent = db.Column(db.Float, default=50.0)
    tags = db.Column(db.String(500), default='')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'amount': self.amount,
            'order_date': self.order_date.strftime('%Y-%m-%d'),
            'is_recurring': self.is_recurring,
            'person_a_percent': self.person_a_percent,
            'person_b_percent': self.person_b_percent,
            'tags': self.tags.split(',') if self.tags else [],
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/expenses')
def get_expenses():
    """Get all expenses grouped by year and month"""
    expenses = ExpenseItem.query.order_by(ExpenseItem.order_date.desc()).all()
    
    # Group by year and month
    grouped = {}
    for expense in expenses:
        year = expense.order_date.year
        month = expense.order_date.month
        
        if year not in grouped:
            grouped[year] = {}
        if month not in grouped[year]:
            grouped[year][month] = []
            
        grouped[year][month].append(expense.to_dict())
    
    return jsonify(grouped)

@app.route('/api/expenses', methods=['POST'])
def create_expense():
    """Create a new expense item"""
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data.get('title') or not data.get('amount'):
            return jsonify({'error': 'Title and amount are required'}), 400
        
        # Parse date
        order_date = datetime.strptime(data['order_date'], '%Y-%m-%d').date()
        
        # Validate percentages
        person_a_percent = float(data.get('person_a_percent', 50))
        person_b_percent = float(data.get('person_b_percent', 50))
        
        if abs(person_a_percent + person_b_percent - 100) > 0.01:
            return jsonify({'error': 'Percentages must sum to 100%'}), 400
        
        # Create expense item
        expense = ExpenseItem(
            title=data['title'],
            amount=float(data['amount']),
            order_date=order_date,
            is_recurring=data.get('is_recurring', False),
            person_a_percent=person_a_percent,
            person_b_percent=person_b_percent,
            tags=','.join(data.get('tags', []))
        )
        
        db.session.add(expense)
        db.session.commit()
        
        return jsonify(expense.to_dict()), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

@app.route('/api/expenses/<int:expense_id>', methods=['PUT'])
def update_expense(expense_id):
    """Update an existing expense item"""
    try:
        expense = ExpenseItem.query.get_or_404(expense_id)
        data = request.get_json()
        
        if 'title' in data:
            expense.title = data['title']
        if 'amount' in data:
            expense.amount = float(data['amount'])
        if 'order_date' in data:
            expense.order_date = datetime.strptime(data['order_date'], '%Y-%m-%d').date()
        if 'is_recurring' in data:
            expense.is_recurring = data['is_recurring']
        if 'person_a_percent' in data:
            expense.person_a_percent = float(data['person_a_percent'])
        if 'person_b_percent' in data:
            expense.person_b_percent = float(data['person_b_percent'])
        if 'tags' in data:
            expense.tags = ','.join(data['tags'])
        
        db.session.commit()
        return jsonify(expense.to_dict())
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

@app.route('/api/expenses/<int:expense_id>', methods=['DELETE'])
def delete_expense(expense_id):
    """Delete an expense item"""
    try:
        expense = ExpenseItem.query.get_or_404(expense_id)
        db.session.delete(expense)
        db.session.commit()
        return jsonify({'message': 'Expense deleted successfully'})
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

@app.route('/api/summary')
def get_summary():
    """Get spending summary by person and month"""
    expenses = ExpenseItem.query.all()
    
    summary = {}
    for expense in expenses:
        year = expense.order_date.year
        month = expense.order_date.month
        key = f"{year}-{month:02d}"
        
        if key not in summary:
            summary[key] = {
                'total': 0,
                'person_a': 0,
                'person_b': 0,
                'items': []
            }
        
        person_a_amount = expense.amount * (expense.person_a_percent / 100)
        person_b_amount = expense.amount * (expense.person_b_percent / 100)
        
        summary[key]['total'] += expense.amount
        summary[key]['person_a'] += person_a_amount
        summary[key]['person_b'] += person_b_amount
        summary[key]['items'].append({
            'title': expense.title,
            'amount': expense.amount,
            'person_a_amount': person_a_amount,
            'person_b_amount': person_b_amount,
            'tags': expense.tags.split(',') if expense.tags else []
        })
    
    return jsonify(summary)

@app.route('/api/tags')
def get_tags():
    """Get all unique tags"""
    expenses = ExpenseItem.query.all()
    tags = set()
    
    for expense in expenses:
        if expense.tags:
            tags.update(expense.tags.split(','))
    
    return jsonify(list(tags))

@app.route('/api/config')
def get_config():
    """Get application configuration for frontend"""
    return jsonify({
        'person_a_name': app.config.get('PERSON_A_NAME', 'Person A'),
        'person_b_name': app.config.get('PERSON_B_NAME', 'Person B'),
        'currency_symbol': app.config.get('CURRENCY_SYMBOL', '€'),
        'suggested_tags': app.config.get('SUGGESTED_TAGS', [])
    })

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(host='0.0.0.0', port=5000, debug=True)