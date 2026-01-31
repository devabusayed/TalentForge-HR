"""
Database models for HR Software
"""
from sqlalchemy import create_engine, Column, Integer, String, Float, Date, DateTime, Boolean, ForeignKey, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship, sessionmaker
from datetime import datetime, date

Base = declarative_base()


class User(Base):
    """User authentication model"""
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(20), default='hr_manager')  # hr_manager, employee, admin
    created_at = Column(DateTime, default=datetime.now)
    is_active = Column(Boolean, default=True)
    
    def __repr__(self):
        return f"<User(username='{self.username}', role='{self.role}')>"


class Department(Base):
    """Department model"""
    __tablename__ = 'departments'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False, unique=True)
    description = Column(Text)
    manager_id = Column(Integer, ForeignKey('employees.id'), nullable=True)
    budget = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.now)
    
    employees = relationship("Employee", back_populates="department", foreign_keys="Employee.department_id")
    manager = relationship("Employee", foreign_keys=[manager_id], remote_side="Employee.id")
    
    def __repr__(self):
        return f"<Department(name='{self.name}')>"


class Employee(Base):
    """Employee model"""
    __tablename__ = 'employees'
    
    id = Column(Integer, primary_key=True)
    employee_id = Column(String(20), unique=True, nullable=False)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    phone = Column(String(20))
    address = Column(Text)
    date_of_birth = Column(Date)
    hire_date = Column(Date, nullable=False)
    position = Column(String(100), nullable=False)
    salary = Column(Float, nullable=False)
    department_id = Column(Integer, ForeignKey('departments.id'))
    manager_id = Column(Integer, ForeignKey('employees.id'), nullable=True)
    status = Column(String(20), default='active')  # active, on_leave, terminated
    photo_path = Column(String(255))
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    
    department = relationship("Department", back_populates="employees", foreign_keys=[department_id])
    manager = relationship("Employee", remote_side=[id], foreign_keys=[manager_id])
    attendances = relationship("Attendance", back_populates="employee", foreign_keys="Attendance.employee_id")
    leaves = relationship("Leave", back_populates="employee", foreign_keys="Leave.employee_id")
    payrolls = relationship("Payroll", back_populates="employee", foreign_keys="Payroll.employee_id")
    reviews = relationship("PerformanceReview", back_populates="employee", foreign_keys="PerformanceReview.employee_id")
    
    def __repr__(self):
        return f"<Employee(employee_id='{self.employee_id}', name='{self.first_name} {self.last_name}')>"


class Attendance(Base):
    """Attendance tracking model"""
    __tablename__ = 'attendances'
    
    id = Column(Integer, primary_key=True)
    employee_id = Column(Integer, ForeignKey('employees.id'), nullable=False)
    date = Column(Date, nullable=False)
    check_in = Column(DateTime)
    check_out = Column(DateTime)
    hours_worked = Column(Float, default=0.0)
    status = Column(String(20), default='present')  # present, absent, late, half_day
    notes = Column(Text)
    created_at = Column(DateTime, default=datetime.now)
    
    employee = relationship("Employee", back_populates="attendances")
    
    def __repr__(self):
        return f"<Attendance(employee_id={self.employee_id}, date='{self.date}')>"


class Leave(Base):
    """Leave management model"""
    __tablename__ = 'leaves'
    
    id = Column(Integer, primary_key=True)
    employee_id = Column(Integer, ForeignKey('employees.id'), nullable=False)
    leave_type = Column(String(50), nullable=False)  # sick, vacation, personal, maternity, paternity
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    days = Column(Integer, nullable=False)
    reason = Column(Text)
    status = Column(String(20), default='pending')  # pending, approved, rejected
    approved_by = Column(Integer, ForeignKey('employees.id'), nullable=True)
    approved_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.now)
    
    employee = relationship("Employee", back_populates="leaves", foreign_keys=[employee_id])
    approver = relationship("Employee", foreign_keys=[approved_by])
    
    def __repr__(self):
        return f"<Leave(employee_id={self.employee_id}, type='{self.leave_type}', status='{self.status}')>"


class Payroll(Base):
    """Payroll model"""
    __tablename__ = 'payrolls'
    
    id = Column(Integer, primary_key=True)
    employee_id = Column(Integer, ForeignKey('employees.id'), nullable=False)
    pay_period_start = Column(Date, nullable=False)
    pay_period_end = Column(Date, nullable=False)
    base_salary = Column(Float, nullable=False)
    overtime_hours = Column(Float, default=0.0)
    overtime_pay = Column(Float, default=0.0)
    bonuses = Column(Float, default=0.0)
    deductions = Column(Float, default=0.0)
    tax = Column(Float, default=0.0)
    net_salary = Column(Float, nullable=False)
    status = Column(String(20), default='pending')  # pending, processed, paid
    payment_date = Column(Date, nullable=True)
    created_at = Column(DateTime, default=datetime.now)
    
    employee = relationship("Employee", back_populates="payrolls")
    
    def __repr__(self):
        return f"<Payroll(employee_id={self.employee_id}, net_salary={self.net_salary})>"


class PerformanceReview(Base):
    """Performance review model"""
    __tablename__ = 'performance_reviews'
    
    id = Column(Integer, primary_key=True)
    employee_id = Column(Integer, ForeignKey('employees.id'), nullable=False)
    review_period_start = Column(Date, nullable=False)
    review_period_end = Column(Date, nullable=False)
    reviewer_id = Column(Integer, ForeignKey('employees.id'), nullable=False)
    rating = Column(Integer, nullable=False)  # 1-5 scale
    goals_achieved = Column(Text)
    strengths = Column(Text)
    areas_for_improvement = Column(Text)
    comments = Column(Text)
    status = Column(String(20), default='draft')  # draft, completed
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    
    employee = relationship("Employee", foreign_keys=[employee_id], back_populates="reviews")
    reviewer = relationship("Employee", foreign_keys=[reviewer_id])
    
    def __repr__(self):
        return f"<PerformanceReview(employee_id={self.employee_id}, rating={self.rating})>"
