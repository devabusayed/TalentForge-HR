"""
Leave Management Screen
"""
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.button import MDRaisedButton, MDFlatButton, MDIconButton
from kivymd.uix.label import MDLabel
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.card import MDCard
from kivymd.uix.textfield import MDTextField
from kivymd.uix.dialog import MDDialog
from kivymd.uix.scrollview import MDScrollView
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from datetime import date, datetime
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from database import DatabaseManager
from models import Leave, Employee
from utils import format_date, calculate_work_days


class LeaveScreen(MDScreen):
    """Leave management screen"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'leaves'
        self.db = DatabaseManager()
        self.dialog = None
        self.build_ui()
    
    def build_ui(self):
        """Build leave management UI"""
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
            text="Leave Management",
            theme_text_color="Primary",
            font_style="H4",
            bold=True
        )
        
        add_btn = MDRaisedButton(
            text="Request Leave",
            size_hint_x=None,
            width=dp(150),
            on_release=self.show_request_dialog
        )
        
        header.add_widget(back_btn)
        header.add_widget(title)
        header.add_widget(BoxLayout())
        header.add_widget(add_btn)
        
        # Leave list
        scroll = MDScrollView()
        self.leave_list = MDBoxLayout(
            orientation='vertical',
            spacing=dp(10),
            size_hint_y=None,
            adaptive_height=True
        )
        scroll.add_widget(self.leave_list)
        
        main_layout.add_widget(header)
        main_layout.add_widget(scroll)
        
        self.add_widget(main_layout)
        
        self.load_leaves()
    
    def load_leaves(self):
        """Load leave requests"""
        self.leave_list.clear_widgets()
        session = self.db.get_session()
        try:
            leaves = session.query(Leave).order_by(Leave.created_at.desc()).all()
            
            if not leaves:
                card = MDCard(
                    padding=dp(20),
                    size_hint_y=None,
                    height=dp(80)
                )
                label = MDLabel(
                    text="No leave requests found",
                    halign="center"
                )
                card.add_widget(label)
                self.leave_list.add_widget(card)
            else:
                for leave in leaves:
                    card = self.create_leave_card(leave)
                    self.leave_list.add_widget(card)
        finally:
            session.close()
    
    def create_leave_card(self, leave):
        """Create leave card"""
        # Color based on status
        if leave.status == 'approved':
            color = (0.2, 0.7, 0.3, 1)
        elif leave.status == 'rejected':
            color = (0.9, 0.3, 0.3, 1)
        else:
            color = (0.9, 0.6, 0.2, 1)
        
        card = MDCard(
            padding=dp(15),
            size_hint_y=None,
            height=dp(140),
            elevation=3,
            radius=[10, 10, 10, 10],
            md_bg_color=color
        )
        
        layout = MDBoxLayout(
            orientation='vertical',
            spacing=dp(5)
        )
        
        emp_name = f"{leave.employee.first_name} {leave.employee.last_name}"
        name_label = MDLabel(
            text=emp_name,
            theme_text_color="Custom",
            text_color=(1, 1, 1, 1),
            font_style="H6",
            bold=True
        )
        
        leave_info = f"{leave.leave_type.upper()} | {format_date(leave.start_date)} to {format_date(leave.end_date)} | {leave.days} days"
        info_label = MDLabel(
            text=leave_info,
            theme_text_color="Custom",
            text_color=(1, 1, 1, 0.9),
            font_style="Body2"
        )
        
        status_label = MDLabel(
            text=f"Status: {leave.status.upper()}",
            theme_text_color="Custom",
            text_color=(1, 1, 1, 0.9),
            font_style="Body1",
            bold=True
        )
        
        if leave.reason:
            reason_label = MDLabel(
                text=f"Reason: {leave.reason[:50]}...",
                theme_text_color="Custom",
                text_color=(1, 1, 1, 0.8),
                font_style="Caption"
            )
            layout.add_widget(reason_label)
        
        # Action buttons for pending leaves
        if leave.status == 'pending':
            action_layout = MDBoxLayout(
                orientation='horizontal',
                spacing=dp(10),
                size_hint_y=None,
                height=dp(40)
            )
            
            approve_btn = MDRaisedButton(
                text="Approve",
                size_hint_x=0.5,
                md_bg_color=(0.2, 0.8, 0.4, 1),
                on_release=lambda x, l=leave: self.approve_leave(l)
            )
            
            reject_btn = MDRaisedButton(
                text="Reject",
                size_hint_x=0.5,
                md_bg_color=(0.9, 0.3, 0.3, 1),
                on_release=lambda x, l=leave: self.reject_leave(l)
            )
            
            action_layout.add_widget(approve_btn)
            action_layout.add_widget(reject_btn)
            layout.add_widget(action_layout)
        
        layout.add_widget(name_label)
        layout.add_widget(info_label)
        layout.add_widget(status_label)
        
        card.add_widget(layout)
        return card
    
    def show_request_dialog(self, instance):
        """Show leave request dialog"""
        session = self.db.get_session()
        try:
            employees = session.query(Employee).filter_by(status='active').all()
            
            content = MDBoxLayout(
                orientation='vertical',
                spacing=dp(15),
                size_hint_y=None,
                height=dp(500)
            )
            
            scroll = MDScrollView()
            form = MDBoxLayout(
                orientation='vertical',
                spacing=dp(10),
                size_hint_y=None,
                adaptive_height=True
            )
            
            # Employee selection (simplified - using first employee for demo)
            self.employee_field = MDTextField(
                hint_text="Employee (using first employee)",
                mode="fill",
                size_hint_y=None,
                height=dp(60),
                disabled=True
            )
            
            self.leave_type_field = MDTextField(
                hint_text="Leave Type (sick, vacation, personal, etc.)",
                mode="fill",
                size_hint_y=None,
                height=dp(60)
            )
            
            self.start_date_field = MDTextField(
                hint_text="Start Date (YYYY-MM-DD)",
                mode="fill",
                size_hint_y=None,
                height=dp(60)
            )
            
            self.end_date_field = MDTextField(
                hint_text="End Date (YYYY-MM-DD)",
                mode="fill",
                size_hint_y=None,
                height=dp(60)
            )
            
            self.reason_field = MDTextField(
                hint_text="Reason",
                mode="fill",
                size_hint_y=None,
                height=dp(100),
                multiline=True
            )
            
            if employees:
                self.employee_field.text = f"{employees[0].first_name} {employees[0].last_name}"
            
            form.add_widget(self.employee_field)
            form.add_widget(self.leave_type_field)
            form.add_widget(self.start_date_field)
            form.add_widget(self.end_date_field)
            form.add_widget(self.reason_field)
            
            scroll.add_widget(form)
            content.add_widget(scroll)
            
            self.dialog = MDDialog(
                title="Request Leave",
                type="custom",
                content_cls=content,
                buttons=[
                    MDFlatButton(
                        text="CANCEL",
                        on_release=self.close_dialog
                    ),
                    MDRaisedButton(
                        text="SUBMIT",
                        on_release=lambda x: self.submit_leave(employees[0] if employees else None)
                    )
                ],
                size_hint=(0.9, 0.9)
            )
            self.dialog.open()
        finally:
            session.close()
    
    def submit_leave(self, employee):
        """Submit leave request"""
        if not employee:
            return
        
        session = self.db.get_session()
        try:
            start_date = datetime.strptime(self.start_date_field.text, "%Y-%m-%d").date()
            end_date = datetime.strptime(self.end_date_field.text, "%Y-%m-%d").date()
            days = calculate_work_days(start_date, end_date)
            
            leave = Leave(
                employee_id=employee.id,
                leave_type=self.leave_type_field.text,
                start_date=start_date,
                end_date=end_date,
                days=days,
                reason=self.reason_field.text,
                status='pending'
            )
            
            session.add(leave)
            session.commit()
            self.close_dialog(None)
            self.load_leaves()
        except Exception as e:
            session.rollback()
            print(f"Error submitting leave: {e}")
        finally:
            session.close()
    
    def approve_leave(self, leave):
        """Approve leave request"""
        session = self.db.get_session()
        try:
            leave.status = 'approved'
            leave.approved_at = datetime.now()
            # In real app, set approved_by to current user
            session.commit()
            self.load_leaves()
        except Exception as e:
            session.rollback()
            print(f"Error approving leave: {e}")
        finally:
            session.close()
    
    def reject_leave(self, leave):
        """Reject leave request"""
        session = self.db.get_session()
        try:
            leave.status = 'rejected'
            leave.approved_at = datetime.now()
            session.commit()
            self.load_leaves()
        except Exception as e:
            session.rollback()
            print(f"Error rejecting leave: {e}")
        finally:
            session.close()
    
    def close_dialog(self, instance):
        """Close dialog"""
        if self.dialog:
            self.dialog.dismiss()
            self.dialog = None
    
    def go_back(self, instance):
        """Navigate back to dashboard"""
        app = MDApp.get_running_app()
        app.root.current = 'dashboard'
    
    def on_enter(self):
        """Called when screen is entered"""
        self.load_leaves()
