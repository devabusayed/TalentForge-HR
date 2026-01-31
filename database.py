"""
Database management and initialization
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, User, Employee, Department
import bcrypt
from datetime import date

DATABASE_URL = "sqlite:///hr_software.db"


class DatabaseManager:
    """Manages database connections and operations"""
    
    def __init__(self, database_url=DATABASE_URL):
        self.engine = create_engine(database_url, echo=False)
        self.SessionLocal = sessionmaker(bind=self.engine)
        self.init_database()
    
    def init_database(self):
        """Initialize database and create tables"""
        Base.metadata.create_all(self.engine)
        self.create_default_data()
    
    def get_session(self):
        """Get a new database session"""
        return self.SessionLocal()
    
    def create_default_data(self):
        """Create default admin user and sample data"""
        session = self.get_session()
        try:
            # Check if admin user exists
            admin = session.query(User).filter_by(username='admin').first()
            if not admin:
                # Create default admin user
                password_hash = bcrypt.hashpw('admin123'.encode('utf-8'), bcrypt.gensalt())
                admin = User(
                    username='admin',
                    email='admin@hrsoftware.com',
                    password_hash=password_hash.decode('utf-8'),
                    role='admin'
                )
                session.add(admin)
                
                # Create sample department
                dept = session.query(Department).filter_by(name='Human Resources').first()
                if not dept:
                    hr_dept = Department(
                        name='Human Resources',
                        description='HR Department'
                    )
                    session.add(hr_dept)
                    session.flush()
                    
                    # Create sample employee
                    sample_emp = Employee(
                        employee_id='EMP001',
                        first_name='John',
                        last_name='Doe',
                        email='john.doe@company.com',
                        phone='+1234567890',
                        hire_date=date(2020, 1, 15),
                        position='HR Manager',
                        salary=75000.0,
                        department_id=hr_dept.id,
                        status='active'
                    )
                    session.add(sample_emp)
                
                session.commit()
        except Exception as e:
            session.rollback()
            print(f"Error creating default data: {e}")
        finally:
            session.close()
    
    def verify_password(self, password, password_hash):
        """Verify password against hash"""
        return bcrypt.checkpw(password.encode('utf-8'), password_hash.encode('utf-8'))
    
    def hash_password(self, password):
        """Hash a password"""
        return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
