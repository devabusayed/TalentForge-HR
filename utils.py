"""
Utility functions
"""
from datetime import datetime, date, timedelta
from dateutil.relativedelta import relativedelta


def format_date(d):
    """Format date to string"""
    if d is None:
        return ""
    if isinstance(d, datetime):
        return d.strftime("%Y-%m-%d %H:%M")
    if isinstance(d, date):
        return d.strftime("%Y-%m-%d")
    return str(d)


def format_currency(amount):
    """Format amount as currency"""
    return f"${amount:,.2f}"


def calculate_age(birth_date):
    """Calculate age from birth date"""
    if not birth_date:
        return None
    today = date.today()
    return relativedelta(today, birth_date).years


def calculate_work_days(start_date, end_date):
    """Calculate working days between two dates"""
    if not start_date or not end_date:
        return 0
    
    days = 0
    current = start_date
    while current <= end_date:
        # Skip weekends (Saturday=5, Sunday=6)
        if current.weekday() < 5:
            days += 1
        current += timedelta(days=1)
    return days


def generate_employee_id(session, prefix='EMP'):
    """Generate unique employee ID"""
    from models import Employee
    
    # Get the last employee ID
    last_emp = session.query(Employee).order_by(Employee.id.desc()).first()
    
    if last_emp and last_emp.employee_id.startswith(prefix):
        try:
            num = int(last_emp.employee_id.replace(prefix, ''))
            new_num = num + 1
        except:
            new_num = 1
    else:
        new_num = 1
    
    return f"{prefix}{new_num:04d}"
