"""
Main Application Entry Point
HR Management System
"""
from kivymd.app import MDApp
from kivymd.uix.screenmanager import MDScreenManager
from kivy.core.window import Window

# Import screens
import sys
import os

# Add current directory to path
sys.path.append(os.path.dirname(__file__))

from ui.login_screen import LoginScreen
from ui.register_screen import RegisterScreen
from ui.dashboard_screen import DashboardScreen
from ui.employee_screen import EmployeeScreen
from ui.department_screen import DepartmentScreen
from ui.attendance_screen import AttendanceScreen
from ui.leave_screen import LeaveScreen
from ui.payroll_screen import PayrollScreen
from ui.performance_screen import PerformanceScreen
from ui.reports_screen import ReportsScreen


class TalentForgeHRApp(MDApp):
    """TalentForge HR - Modern HR Management Application"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.current_user = None
        self.theme_cls.theme_style = "Light"
        self.theme_cls.primary_palette = "Blue"
        self.theme_cls.accent_palette = "Teal"
    
    def build(self):
        """Build the application"""
        # Set window size - Responsive
        Window.size = (1200, 800)
        try:
            Window.minimum_width = 800
            Window.minimum_height = 600
        except:
            # Fallback for systems that don't support minimum size
            pass
        
        # Create screen manager
        sm = MDScreenManager()
        
        # Add all screens
        sm.add_widget(LoginScreen())
        sm.add_widget(RegisterScreen())
        sm.add_widget(DashboardScreen())
        sm.add_widget(EmployeeScreen())
        sm.add_widget(DepartmentScreen())
        sm.add_widget(AttendanceScreen())
        sm.add_widget(LeaveScreen())
        sm.add_widget(PayrollScreen())
        sm.add_widget(PerformanceScreen())
        sm.add_widget(ReportsScreen())
        
        # Start with login screen
        sm.current = 'login'
        
        return sm
    
    def on_start(self):
        """Called when app starts"""
        # Initialize database
        from database import DatabaseManager
        db = DatabaseManager()
        print("HR Management System initialized successfully!")


if __name__ == '__main__':
    TalentForgeHRApp().run()
