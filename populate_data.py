"""
Script to populate database with realistic example data
"""
from database import DatabaseManager
from models import (
    User, Employee, Department, Attendance, Leave, Payroll, PerformanceReview
)
from datetime import date, datetime, timedelta
import random

db = DatabaseManager()


def populate_departments(session):
    """Create departments"""
    departments_data = [
        {"name": "Human Resources", "description": "HR Department managing recruitment, employee relations, and organizational development"},
        {"name": "Information Technology", "description": "IT Department handling software development, infrastructure, and technical support"},
        {"name": "Sales & Marketing", "description": "Sales and marketing team driving business growth and customer acquisition"},
        {"name": "Finance & Accounting", "description": "Financial management, accounting, and budget planning"},
        {"name": "Operations", "description": "Day-to-day operations and process management"},
        {"name": "Customer Support", "description": "Customer service and support team"},
    ]
    
    departments = []
    for dept_data in departments_data:
        dept = Department(**dept_data)
        session.add(dept)
        departments.append(dept)
    
    session.flush()
    return departments


def populate_employees(session, departments):
    """Create employees"""
    employees_data = [
        # HR Department
        {"employee_id": "EMP0001", "first_name": "Sarah", "last_name": "Johnson", 
         "email": "sarah.johnson@company.com", "phone": "+1-555-0101", 
         "position": "HR Director", "salary": 95000, "department": departments[0],
         "hire_date": date(2018, 3, 15), "status": "active"},
        {"employee_id": "EMP0002", "first_name": "Michael", "last_name": "Chen", 
         "email": "michael.chen@company.com", "phone": "+1-555-0102", 
         "position": "HR Manager", "salary": 75000, "department": departments[0],
         "hire_date": date(2019, 6, 1), "status": "active"},
        {"employee_id": "EMP0003", "first_name": "Emily", "last_name": "Rodriguez", 
         "email": "emily.rodriguez@company.com", "phone": "+1-555-0103", 
         "position": "Recruitment Specialist", "salary": 55000, "department": departments[0],
         "hire_date": date(2020, 2, 10), "status": "active"},
        
        # IT Department
        {"employee_id": "EMP0004", "first_name": "David", "last_name": "Kim", 
         "email": "david.kim@company.com", "phone": "+1-555-0201", 
         "position": "CTO", "salary": 140000, "department": departments[1],
         "hire_date": date(2017, 1, 5), "status": "active"},
        {"employee_id": "EMP0005", "first_name": "Jennifer", "last_name": "Williams", 
         "email": "jennifer.williams@company.com", "phone": "+1-555-0202", 
         "position": "Senior Software Engineer", "salary": 110000, "department": departments[1],
         "hire_date": date(2018, 8, 20), "status": "active"},
        {"employee_id": "EMP0006", "first_name": "Robert", "last_name": "Taylor", 
         "email": "robert.taylor@company.com", "phone": "+1-555-0203", 
         "position": "Software Engineer", "salary": 85000, "department": departments[1],
         "hire_date": date(2020, 4, 12), "status": "active"},
        {"employee_id": "EMP0007", "first_name": "Lisa", "last_name": "Anderson", 
         "email": "lisa.anderson@company.com", "phone": "+1-555-0204", 
         "position": "DevOps Engineer", "salary": 95000, "department": departments[1],
         "hire_date": date(2019, 9, 3), "status": "active"},
        {"employee_id": "EMP0008", "first_name": "James", "last_name": "Martinez", 
         "email": "james.martinez@company.com", "phone": "+1-555-0205", 
         "position": "IT Support Specialist", "salary": 50000, "department": departments[1],
         "hire_date": date(2021, 1, 15), "status": "active"},
        
        # Sales & Marketing
        {"employee_id": "EMP0009", "first_name": "Amanda", "last_name": "Brown", 
         "email": "amanda.brown@company.com", "phone": "+1-555-0301", 
         "position": "Sales Director", "salary": 120000, "department": departments[2],
         "hire_date": date(2018, 5, 10), "status": "active"},
        {"employee_id": "EMP0010", "first_name": "Christopher", "last_name": "Davis", 
         "email": "christopher.davis@company.com", "phone": "+1-555-0302", 
         "position": "Sales Manager", "salary": 80000, "department": departments[2],
         "hire_date": date(2019, 3, 22), "status": "active"},
        {"employee_id": "EMP0011", "first_name": "Jessica", "last_name": "Wilson", 
         "email": "jessica.wilson@company.com", "phone": "+1-555-0303", 
         "position": "Marketing Manager", "salary": 75000, "department": departments[2],
         "hire_date": date(2020, 7, 8), "status": "active"},
        {"employee_id": "EMP0012", "first_name": "Daniel", "last_name": "Moore", 
         "email": "daniel.moore@company.com", "phone": "+1-555-0304", 
         "position": "Sales Representative", "salary": 55000, "department": departments[2],
         "hire_date": date(2021, 2, 14), "status": "active"},
        
        # Finance & Accounting
        {"employee_id": "EMP0013", "first_name": "Patricia", "last_name": "Jackson", 
         "email": "patricia.jackson@company.com", "phone": "+1-555-0401", 
         "position": "CFO", "salary": 150000, "department": departments[3],
         "hire_date": date(2017, 2, 1), "status": "active"},
        {"employee_id": "EMP0014", "first_name": "Matthew", "last_name": "White", 
         "email": "matthew.white@company.com", "phone": "+1-555-0402", 
         "position": "Senior Accountant", "salary": 70000, "department": departments[3],
         "hire_date": date(2019, 4, 5), "status": "active"},
        {"employee_id": "EMP0015", "first_name": "Michelle", "last_name": "Harris", 
         "email": "michelle.harris@company.com", "phone": "+1-555-0403", 
         "position": "Financial Analyst", "salary": 65000, "department": departments[3],
         "hire_date": date(2020, 9, 12), "status": "active"},
        
        # Operations
        {"employee_id": "EMP0016", "first_name": "Andrew", "last_name": "Clark", 
         "email": "andrew.clark@company.com", "phone": "+1-555-0501", 
         "position": "Operations Manager", "salary": 85000, "department": departments[4],
         "hire_date": date(2018, 11, 20), "status": "active"},
        {"employee_id": "EMP0017", "first_name": "Nicole", "last_name": "Lewis", 
         "email": "nicole.lewis@company.com", "phone": "+1-555-0502", 
         "position": "Operations Coordinator", "salary": 50000, "department": departments[4],
         "hire_date": date(2021, 3, 1), "status": "active"},
        
        # Customer Support
        {"employee_id": "EMP0018", "first_name": "Kevin", "last_name": "Walker", 
         "email": "kevin.walker@company.com", "phone": "+1-555-0601", 
         "position": "Support Manager", "salary": 60000, "department": departments[5],
         "hire_date": date(2019, 7, 15), "status": "active"},
        {"employee_id": "EMP0019", "first_name": "Stephanie", "last_name": "Hall", 
         "email": "stephanie.hall@company.com", "phone": "+1-555-0602", 
         "position": "Customer Support Specialist", "salary": 45000, "department": departments[5],
         "hire_date": date(2020, 5, 20), "status": "active"},
        {"employee_id": "EMP0020", "first_name": "Ryan", "last_name": "Allen", 
         "email": "ryan.allen@company.com", "phone": "+1-555-0603", 
         "position": "Customer Support Specialist", "salary": 45000, "department": departments[5],
         "hire_date": date(2021, 6, 10), "status": "active"},
    ]
    
    employees = []
    for emp_data in employees_data:
        dept = emp_data.pop("department")
        emp = Employee(**emp_data, department_id=dept.id)
        session.add(emp)
        employees.append(emp)
    
    session.flush()
    
    # Set managers
    employees[0].manager_id = None  # HR Director
    employees[1].manager_id = employees[0].id  # HR Manager reports to HR Director
    employees[2].manager_id = employees[1].id  # Recruitment Specialist reports to HR Manager
    
    employees[3].manager_id = None  # CTO
    employees[4].manager_id = employees[3].id  # Senior Engineer reports to CTO
    employees[5].manager_id = employees[4].id  # Engineer reports to Senior Engineer
    employees[6].manager_id = employees[3].id  # DevOps reports to CTO
    employees[7].manager_id = employees[6].id  # IT Support reports to DevOps
    
    employees[8].manager_id = None  # Sales Director
    employees[9].manager_id = employees[8].id  # Sales Manager reports to Sales Director
    employees[10].manager_id = employees[8].id  # Marketing Manager reports to Sales Director
    employees[11].manager_id = employees[9].id  # Sales Rep reports to Sales Manager
    
    employees[12].manager_id = None  # CFO
    employees[13].manager_id = employees[12].id  # Senior Accountant reports to CFO
    employees[14].manager_id = employees[13].id  # Financial Analyst reports to Senior Accountant
    
    employees[15].manager_id = None  # Operations Manager
    employees[16].manager_id = employees[15].id  # Operations Coordinator reports to Operations Manager
    
    employees[17].manager_id = None  # Support Manager
    employees[18].manager_id = employees[17].id  # Support Specialist reports to Support Manager
    employees[19].manager_id = employees[17].id  # Support Specialist reports to Support Manager
    
    # Set department managers
    departments[0].manager_id = employees[0].id  # HR Director
    departments[1].manager_id = employees[3].id  # CTO
    departments[2].manager_id = employees[8].id  # Sales Director
    departments[3].manager_id = employees[12].id  # CFO
    departments[4].manager_id = employees[15].id  # Operations Manager
    departments[5].manager_id = employees[17].id  # Support Manager
    
    return employees


def populate_attendance(session, employees):
    """Create attendance records for the last 30 days"""
    today = date.today()
    attendance_records = []
    
    for i in range(30):  # Last 30 days
        record_date = today - timedelta(days=i)
        
        # Skip weekends
        if record_date.weekday() >= 5:  # Saturday = 5, Sunday = 6
            continue
        
        for emp in employees:
            if emp.status != 'active':
                continue
            
            # Randomly mark some as absent or late
            rand = random.random()
            if rand < 0.05:  # 5% absent
                status = 'absent'
                check_in = None
                check_out = None
                hours = 0
            elif rand < 0.10:  # 5% late
                status = 'late'
                check_in = datetime.combine(record_date, datetime.min.time().replace(hour=9, minute=random.randint(15, 45)))
                check_out = datetime.combine(record_date, datetime.min.time().replace(hour=17, minute=random.randint(0, 30)))
                hours = 7.5
            else:  # 90% present
                status = 'present'
                check_in = datetime.combine(record_date, datetime.min.time().replace(hour=8, minute=random.randint(45, 59)))
                check_out = datetime.combine(record_date, datetime.min.time().replace(hour=17, minute=random.randint(0, 30)))
                hours = (check_out - check_in).total_seconds() / 3600
            
            attendance = Attendance(
                employee_id=emp.id,
                date=record_date,
                check_in=check_in,
                check_out=check_out,
                hours_worked=hours,
                status=status
            )
            session.add(attendance)
            attendance_records.append(attendance)
    
    return attendance_records


def populate_leaves(session, employees):
    """Create leave requests"""
    leave_types = ['sick', 'vacation', 'personal', 'maternity', 'paternity']
    statuses = ['pending', 'approved', 'rejected']
    
    leaves = []
    
    # Create some past approved leaves
    for i in range(10):
        emp = random.choice(employees)
        leave_type = random.choice(leave_types)
        start_date = date.today() - timedelta(days=random.randint(60, 180))
        days = random.randint(1, 5)
        end_date = start_date + timedelta(days=days-1)
        
        leave = Leave(
            employee_id=emp.id,
            leave_type=leave_type,
            start_date=start_date,
            end_date=end_date,
            days=days,
            reason=f"Personal {leave_type} leave",
            status='approved',
            approved_by=employees[0].id,  # Approved by HR Director
            approved_at=start_date - timedelta(days=5)
        )
        session.add(leave)
        leaves.append(leave)
    
    # Create some pending leaves
    for i in range(5):
        emp = random.choice(employees)
        leave_type = random.choice(['vacation', 'personal', 'sick'])
        start_date = date.today() + timedelta(days=random.randint(7, 30))
        days = random.randint(2, 7)
        end_date = start_date + timedelta(days=days-1)
        
        leave = Leave(
            employee_id=emp.id,
            leave_type=leave_type,
            start_date=start_date,
            end_date=end_date,
            days=days,
            reason=f"Requesting {days} days of {leave_type} leave",
            status='pending'
        )
        session.add(leave)
        leaves.append(leave)
    
    return leaves


def populate_payroll(session, employees):
    """Create payroll records"""
    payrolls = []
    
    # Create payroll for last 3 months
    for month_offset in range(3, 0, -1):
        period_end = date.today().replace(day=1) - timedelta(days=month_offset * 30)
        period_start = period_end.replace(day=1)
        
        for emp in employees:
            if emp.status != 'active':
                continue
            
            base_salary = emp.salary
            overtime_hours = random.uniform(0, 10)
            overtime_rate = base_salary / 160
            overtime_pay = overtime_hours * overtime_rate * 1.5
            bonuses = random.uniform(0, 2000) if random.random() < 0.3 else 0  # 30% chance of bonus
            
            gross = base_salary + overtime_pay + bonuses
            tax = gross * 0.15
            deductions = random.uniform(100, 500)  # Insurance, etc.
            net_salary = gross - tax - deductions
            
            payroll = Payroll(
                employee_id=emp.id,
                pay_period_start=period_start,
                pay_period_end=period_end,
                base_salary=base_salary,
                overtime_hours=overtime_hours,
                overtime_pay=overtime_pay,
                bonuses=bonuses,
                deductions=deductions,
                tax=tax,
                net_salary=net_salary,
                status='processed',
                payment_date=period_end + timedelta(days=5)
            )
            session.add(payroll)
            payrolls.append(payroll)
    
    return payrolls


def populate_performance_reviews(session, employees):
    """Create performance reviews"""
    reviews = []
    
    # Create reviews for each employee (annual reviews)
    for emp in employees:
        if emp.status != 'active':
            continue
        
        # Create review for last year
        review_end = date.today() - timedelta(days=random.randint(30, 90))
        review_start = review_end - timedelta(days=365)
        
        rating = random.randint(3, 5)  # Most employees rate 3-5
        
        strengths = [
            "Strong technical skills and problem-solving abilities",
            "Excellent communication and teamwork",
            "Proactive approach to work and takes initiative",
            "Consistent high-quality deliverables",
            "Great leadership and mentoring capabilities"
        ]
        
        improvements = [
            "Could improve time management skills",
            "Would benefit from more cross-functional collaboration",
            "Opportunity to take on more leadership responsibilities",
            "Could enhance presentation skills",
            "Room for growth in strategic thinking"
        ]
        
        review = PerformanceReview(
            employee_id=emp.id,
            review_period_start=review_start,
            review_period_end=review_end,
            reviewer_id=employees[0].id,  # Reviewed by HR Director
            rating=rating,
            goals_achieved="Met all quarterly objectives and exceeded expectations in key areas",
            strengths=random.choice(strengths),
            areas_for_improvement=random.choice(improvements),
            comments=f"Overall excellent performance. {emp.first_name} has shown great dedication and growth throughout the review period.",
            status='completed'
        )
        session.add(review)
        reviews.append(review)
    
    return reviews


def main():
    """Main function to populate all data"""
    print("Starting database population...")
    session = db.get_session()
    
    try:
        # Clear existing data (optional - comment out if you want to keep existing data)
        print("Clearing existing data...")
        session.query(PerformanceReview).delete()
        session.query(Payroll).delete()
        session.query(Leave).delete()
        session.query(Attendance).delete()
        session.query(Employee).delete()
        session.query(Department).delete()
        session.commit()
        
        print("Creating departments...")
        departments = populate_departments(session)
        session.commit()
        print(f"Created {len(departments)} departments")
        
        print("Creating employees...")
        employees = populate_employees(session, departments)
        session.commit()
        print(f"Created {len(employees)} employees")
        
        print("Creating attendance records...")
        attendance_records = populate_attendance(session, employees)
        session.commit()
        print(f"Created {len(attendance_records)} attendance records")
        
        print("Creating leave requests...")
        leaves = populate_leaves(session, employees)
        session.commit()
        print(f"Created {len(leaves)} leave requests")
        
        print("Creating payroll records...")
        payrolls = populate_payroll(session, employees)
        session.commit()
        print(f"Created {len(payrolls)} payroll records")
        
        print("Creating performance reviews...")
        reviews = populate_performance_reviews(session, employees)
        session.commit()
        print(f"Created {len(reviews)} performance reviews")
        
        print("\n✅ Database population completed successfully!")
        print(f"\nSummary:")
        print(f"  - Departments: {len(departments)}")
        print(f"  - Employees: {len(employees)}")
        print(f"  - Attendance Records: {len(attendance_records)}")
        print(f"  - Leave Requests: {len(leaves)}")
        print(f"  - Payroll Records: {len(payrolls)}")
        print(f"  - Performance Reviews: {len(reviews)}")
        
    except Exception as e:
        session.rollback()
        print(f"❌ Error populating database: {e}")
        import traceback
        traceback.print_exc()
    finally:
        session.close()


if __name__ == "__main__":
    main()
