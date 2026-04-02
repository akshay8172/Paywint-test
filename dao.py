

from model import Expense, Filter, Total

'''
Table : expenses
columns : name, amount, category, created_date

Table : total
columns : user_id, expense, salary, remaining_amount

'''


def post_expense(expense: Expense) -> bool:
    cursor = None  # Need to get the cursor configuration
    connection = None # Need to get the DB connection configuration it is an auto commit function
    # Db connection codes needed

    try:
        insert_query = '''
        INSERT INTO expenses (name, amount, category, created_date)
        VALUES (%(name)s, %(amount)s,%(category)s,CURRENT_TIMESTAMP)
        '''

        insert_values = {
            'name': expense.name,
            'amount': expense.amount,
            'category': expense.category
        }
        cursor.execute(insert_query, insert_values)

        return True

    except Exception as bug:
        connection.rollback()
        return False
        



def get_expenses():
    cursor = None  # Need to get the cursor configuration
    connection = None # Need to get the DB connection configuration it is an auto commit function
    # Db connection codes needed

    try:
        get_query = '''
        SELECT name, amount, category, created_date
        FROM expenses
        
        '''
        items = cursor.fetchall(get_query, )
        for item in items:
            items = Expense(
                name=item["name"],
                amount=item["amount"],
                category=item["category"]
            )
        
        return items

    except Exception as bug:
        connection.rollback()
        return []
        

def get_expenses_by_filter(filter: Filter) -> Expense:
    cursor = None  # Need to get the cursor configuration
    connection = None # Need to get the DB connection configuration it is an auto commit function
    # Db connection codes needed

    try:
        get_query = '''
        SELECT name, amount, category, created_date
        FROM expenses WHERE created_date = %(filter)s
        
        '''
        get_values = {
            'filter': filter.month
        }
        items = cursor.execute(get_query, get_values)
        for item in items:
            items = Expense(
                name=item["name"],
                amount=item["amount"],
                category=item["category"]
            )
        
        return items

    except Exception as bug:
        connection.rollback()
        return []
    

def get_expenses():
    cursor = None  # Need to get the cursor configuration
    connection = None # Need to get the DB connection configuration it is an auto commit function
    # Db connection codes needed

    try:
        get_query = '''
        SELECT name, amount, category, created_date
        FROM expenses
        
        '''
        items = cursor.fetchall(get_query, )
        for item in items:
            items = Expense(
                name=item["name"],
                amount=item["amount"],
                category=item["category"]
            )
        
        return items

    except Exception as bug:
        connection.rollback()
        return []
        

def get_total_expense(filter: Filter) -> Total:
    cursor = None  # Need to get the cursor configuration
    connection = None # Need to get the DB connection configuration it is an auto commit function
    # Db connection codes needed

    try:
        get_query = '''
        SELECT 
            user_id, 
            SUM(expense) AS total_expense, 
            SUM(salary) AS total_salary
            FROM total
        '''
        items = cursor.execute(get_query, )
        for item in items:
            items = Total(
                expenses=item["total_expense"],
                total_salary=item["total_salary"],
                remaining_amount= item["total_salary"] - item["total_expense"]
            )
        
        return items

    except Exception as bug:
        connection.rollback()
        return []