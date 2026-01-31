"""
Authentication and authorization
"""
from database import DatabaseManager
from models import User

db = DatabaseManager()


class AuthManager:
    """Handles authentication operations"""
    
    @staticmethod
    def login(username, password):
        """Authenticate user"""
        session = db.get_session()
        try:
            user = session.query(User).filter_by(username=username).first()
            if user and user.is_active:
                if db.verify_password(password, user.password_hash):
                    return {
                        'success': True,
                        'user': {
                            'id': user.id,
                            'username': user.username,
                            'email': user.email,
                            'role': user.role
                        }
                    }
            return {'success': False, 'message': 'Invalid username or password'}
        except Exception as e:
            return {'success': False, 'message': f'Error: {str(e)}'}
        finally:
            session.close()
    
    @staticmethod
    def register(username, email, password, role='hr_manager'):
        """Register new user"""
        session = db.get_session()
        try:
            # Check if user exists
            existing_user = session.query(User).filter(
                (User.username == username) | (User.email == email)
            ).first()
            
            if existing_user:
                return {'success': False, 'message': 'Username or email already exists'}
            
            # Create new user
            password_hash = db.hash_password(password)
            new_user = User(
                username=username,
                email=email,
                password_hash=password_hash,
                role=role
            )
            session.add(new_user)
            session.commit()
            
            return {
                'success': True,
                'user': {
                    'id': new_user.id,
                    'username': new_user.username,
                    'email': new_user.email,
                    'role': new_user.role
                }
            }
        except Exception as e:
            session.rollback()
            return {'success': False, 'message': f'Error: {str(e)}'}
        finally:
            session.close()
