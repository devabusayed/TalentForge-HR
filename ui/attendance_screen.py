"""
Attendance Tracking Screen
"""
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.button import MDRaisedButton, MDIconButton
from kivymd.uix.label import MDLabel
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.card import MDCard
from kivymd.uix.scrollview import MDScrollView
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from datetime import datetime, date, timedelta
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from database import DatabaseManager
from models import Attendance, Employee
from utils import format_date


class AttendanceScreen(MDScreen):
    """Attendance tracking screen"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'attendance'
        self.db = DatabaseManager()
        self.build_ui()
    
    def build_ui(self):
        """Build attendance UI"""
        main_layout = MDBoxLayout(
            orientation='vertical',
            spacing=dp(10),
            padding=dp(15)
        )
        
        # Header
        header = MDBoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(60)
        )
        
        back_btn = MDIconButton(
            icon="arrow-left",
            theme_text_color="Primary",
            on_release=self.go_back
        )
        
        title = MDLabel(
            text="Attendance Tracking",
            theme_text_color="Primary",
            font_style="H4",
            bold=True
        )
        
        check_in_btn = MDRaisedButton(
            text="Check In",
            size_hint_x=None,
            width=dp(120),
            md_bg_color=(0.2, 0.7, 0.3, 1),
            on_release=self.check_in
        )
        
        check_out_btn = MDRaisedButton(
            text="Check Out",
            size_hint_x=None,
            width=dp(120),
            md_bg_color=(0.9, 0.4, 0.2, 1),
            on_release=self.check_out
        )
        
        refresh_btn = MDIconButton(
            icon="refresh",
            on_release=lambda x: self.load_attendance()
        )
        
        header.add_widget(back_btn)
        header.add_widget(title)
        header.add_widget(BoxLayout())
        header.add_widget(check_in_btn)
        header.add_widget(check_out_btn)
        header.add_widget(refresh_btn)
        
        # Today's attendance summary
        summary_card = MDCard(
            padding=dp(15),
            size_hint_y=None,
            height=dp(100),
            elevation=3
        )
        
        self.summary_label = MDLabel(
            text="Loading...",
            theme_text_color="Primary",
            font_style="H6"
        )
        
        summary_card.add_widget(self.summary_label)
        
        # Attendance list
        scroll = MDScrollView()
        self.attendance_list = MDBoxLayout(
            orientation='vertical',
            spacing=dp(10),
            size_hint_y=None,
            adaptive_height=True
        )
        scroll.add_widget(self.attendance_list)
        
        main_layout.add_widget(header)
        main_layout.add_widget(summary_card)
        main_layout.add_widget(scroll)
        
        self.add_widget(main_layout)
        
        self.load_attendance()
    
    def check_in(self, instance):
        """Check in for today"""
        app = MDApp.get_running_app()
        if not app.current_user:
            return
        
        session = self.db.get_session()
        try:
            # Get employee by user
            # For demo, use first employee
            employee = session.query(Employee).first()
            if not employee:
                return
            
            today = date.today()
            # Check if already checked in today
            existing = session.query(Attendance).filter_by(
                employee_id=employee.id,
                date=today
            ).first()
            
            if existing and existing.check_in:
                return  # Already checked in
            
            if existing:
                existing.check_in = datetime.now()
            else:
                attendance = Attendance(
                    employee_id=employee.id,
                    date=today,
                    check_in=datetime.now(),
                    status='present'
                )
                session.add(attendance)
            
            session.commit()
            self.load_attendance()
        except Exception as e:
            session.rollback()
            print(f"Error checking in: {e}")
        finally:
            session.close()
    
    def check_out(self, instance):
        """Check out for today"""
        app = MDApp.get_running_app()
        if not app.current_user:
            return
        
        session = self.db.get_session()
        try:
            employee = session.query(Employee).first()
            if not employee:
                return
            
            today = date.today()
            attendance = session.query(Attendance).filter_by(
                employee_id=employee.id,
                date=today
            ).first()
            
            if attendance and attendance.check_in:
                attendance.check_out = datetime.now()
                # Calculate hours worked
                if attendance.check_in and attendance.check_out:
                    delta = attendance.check_out - attendance.check_in
                    attendance.hours_worked = delta.total_seconds() / 3600
                session.commit()
                self.load_attendance()
        except Exception as e:
            session.rollback()
            print(f"Error checking out: {e}")
        finally:
            session.close()
    
    def load_attendance(self):
        """Load attendance records"""
        self.attendance_list.clear_widgets()
        session = self.db.get_session()
        try:
            # Get today's summary
            today = date.today()
            today_attendance = session.query(Attendance).filter_by(date=today).all()
            
            present_count = len([a for a in today_attendance if a.status == 'present'])
            total_employees = session.query(Employee).filter_by(status='active').count()
            
            self.summary_label.text = f"Today: {present_count}/{total_employees} employees present"
            
            # Get recent attendance (last 7 days)
            week_ago = today - timedelta(days=7)
            recent_attendance = session.query(Attendance).filter(
                Attendance.date >= week_ago
            ).order_by(Attendance.date.desc()).all()
            
            if not recent_attendance:
                card = MDCard(
                    padding=dp(20),
                    size_hint_y=None,
                    height=dp(80)
                )
                label = MDLabel(
                    text="No attendance records found",
                    halign="center"
                )
                card.add_widget(label)
                self.attendance_list.add_widget(card)
            else:
                for att in recent_attendance:
                    card = self.create_attendance_card(att)
                    self.attendance_list.add_widget(card)
        finally:
            session.close()
    
    def create_attendance_card(self, attendance):
        """Create attendance card"""
        card = MDCard(
            padding=dp(15),
            size_hint_y=None,
            height=dp(100),
            elevation=2,
            radius=[5, 5, 5, 5]
        )
        
        layout = MDBoxLayout(
            orientation='horizontal',
            spacing=dp(15)
        )
        
        info_layout = MDBoxLayout(
            orientation='vertical',
            spacing=dp(5),
            size_hint_x=0.8
        )
        
        emp_name = f"{attendance.employee.first_name} {attendance.employee.last_name}"
        date_str = format_date(attendance.date)
        
        name_label = MDLabel(
            text=emp_name,
            theme_text_color="Primary",
            font_style="H6",
            bold=True
        )
        
        check_in_str = format_date(attendance.check_in) if attendance.check_in else "Not checked in"
        check_out_str = format_date(attendance.check_out) if attendance.check_out else "Not checked out"
        hours_str = f"{attendance.hours_worked:.2f} hours" if attendance.hours_worked else "0 hours"
        
        details_label = MDLabel(
            text=f"{date_str} | In: {check_in_str} | Out: {check_out_str} | {hours_str}",
            theme_text_color="Secondary",
            font_style="Body2"
        )
        
        status_label = MDLabel(
            text=f"Status: {attendance.status}",
            theme_text_color="Secondary",
            font_style="Caption"
        )
        
        info_layout.add_widget(name_label)
        info_layout.add_widget(details_label)
        info_layout.add_widget(status_label)
        
        layout.add_widget(info_layout)
        layout.add_widget(BoxLayout())
        
        card.add_widget(layout)
        return card
    
    def go_back(self, instance):
        """Navigate back to dashboard"""
        app = MDApp.get_running_app()
        app.root.current = 'dashboard'
    
    def on_enter(self):
        """Called when screen is entered"""
        self.load_attendance()
