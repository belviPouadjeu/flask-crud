# Import libraries
from flask import Flask, redirect, request, render_template, url_for

# Instantiate Flask functionality
app = Flask(__name__)

# Sample data
transactions = [
    {'id': 1, 'date': '2023-06-01', 'amount': 100, 'description': 'Salary deposit', 'category': 'income'},
    {'id': 2, 'date': '2023-06-02', 'amount': -200, 'description': 'Grocery shopping', 'category': 'food'},
    {'id': 3, 'date': '2023-06-03', 'amount': 300, 'description': 'Freelance payment', 'category': 'income'},
    {'id': 4, 'date': '2023-06-04', 'amount': -50, 'description': 'Gas station', 'category': 'transportation'},
    {'id': 5, 'date': '2023-06-05', 'amount': -150, 'description': 'Electric bill', 'category': 'utilities'},
    {'id': 6, 'date': '2023-06-06', 'amount': 75, 'description': 'Cashback reward', 'category': 'income'},
    {'id': 7, 'date': '2023-06-07', 'amount': -25, 'description': 'Coffee shop', 'category': 'food'},
    {'id': 8, 'date': '2023-06-08', 'amount': -80, 'description': 'Internet bill', 'category': 'utilities'},
    {'id': 9, 'date': '2023-06-09', 'amount': 500, 'description': 'Bonus payment', 'category': 'income'},
    {'id': 10, 'date': '2023-06-10', 'amount': -120, 'description': 'Clothing store', 'category': 'shopping'},
    {'id': 11, 'date': '2023-06-11', 'amount': -35, 'description': 'Restaurant dinner', 'category': 'food'},
    {'id': 12, 'date': '2023-06-12', 'amount': -60, 'description': 'Phone bill', 'category': 'utilities'},
    {'id': 13, 'date': '2023-06-13', 'amount': 200, 'description': 'Tax refund', 'category': 'income'},
    {'id': 14, 'date': '2023-06-14', 'amount': -90, 'description': 'Gym membership', 'category': 'health'},
    {'id': 15, 'date': '2023-06-15', 'amount': -300, 'description': 'Car repair', 'category': 'transportation'}
]

# Helper function to get next available ID
def get_next_id():
    if not transactions:
        return 1
    return max(transaction['id'] for transaction in transactions) + 1

# Read operation
@app.route("/")
def get_transactions():
    total = sum(t['amount'] for t in transactions)
    return render_template("transactions.html", transactions=transactions, total_balance=total)

# Create operation
@app.route("/add", methods=["GET", "POST"])
def add_transaction():
    if request.method == 'POST':
        # Improved: Include description and category fields
        transaction = {
            'id': get_next_id(),  # Better ID generation
            'date': request.form['date'],
            'amount': float(request.form['amount']),
            'description': request.form.get('description', ''),  # Optional field with default
            'category': request.form.get('category', 'other')    # Optional field with default
        }
        transactions.append(transaction)
        return redirect(url_for("get_transactions"))
    
    return render_template("form.html")

# Update operation
@app.route("/edit/<int:transaction_id>", methods=["GET", "POST"])
def edit_transaction(transaction_id):
    # Find transaction first
    transaction = next((t for t in transactions if t['id'] == transaction_id), None)
    
    if not transaction:
        return {"message": "Transaction not found"}, 404
    
    if request.method == 'POST':
        # Update all fields
        transaction['date'] = request.form['date']
        transaction['amount'] = float(request.form['amount'])
        transaction['description'] = request.form.get('description', transaction.get('description', ''))
        transaction['category'] = request.form.get('category', transaction.get('category', 'other'))
        
        return redirect(url_for("get_transactions"))
    
    return render_template("edit.html", transaction=transaction)

# Delete operation
@app.route("/delete/<int:transaction_id>")
def delete_transaction(transaction_id):
    # More efficient deletion using list comprehension
    global transactions
    original_length = len(transactions)
    transactions = [t for t in transactions if t['id'] != transaction_id]
    
    # Optional: Check if deletion was successful
    if len(transactions) == original_length:
        return {"message": "Transaction not found"}, 404
    
    return redirect(url_for("get_transactions"))

# Additional route: Get transactions by category
@app.route("/category/<category>")
def get_by_category(category):
    filtered_transactions = [t for t in transactions if t['category'] == category]
    total = sum(t['amount'] for t in filtered_transactions)
    return render_template("transactions.html", transactions=filtered_transactions, total_balance=total)

# Search transactions by amount range
@app.route("/search", methods=["GET", "POST"])
def search_transactions():
    if request.method == 'POST':
        min_amount = float(request.form['min_amount'])
        max_amount = float(request.form['max_amount'])
        filtered_transactions = [t for t in transactions if min_amount <= t['amount'] <= max_amount]
        total = sum(t['amount'] for t in filtered_transactions)
        return render_template("transactions.html", transactions=filtered_transactions, total_balance=total)
    
    return render_template("search.html")

# Total balance route
@app.route("/balance")
def total_balance():
    balance = sum(t['amount'] for t in transactions)
    return f"Total Balance: {balance}"

# Run the Flask app
if __name__ == "__main__":
    app.run(debug=True)