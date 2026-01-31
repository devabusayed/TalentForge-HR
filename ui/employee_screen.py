"""
Employee Management Screen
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
from kivymd.uix.list import OneLineListItem, MDList
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from datetime import date, datetime
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from database import DatabaseManager
from models import Employee, Department
from utils import format_date, format_currency, generate_employee_id


class EmployeeScreen(MDScreen):
    """Employee management screen"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'employees'
        self.db = DatabaseManager()
        self.dialog = None
        self.current_employee = None
        self.build_ui()
    
    def build_ui(self):
        """Build employee management UI"""
        main_layout = MDBoxLayout(
            orientation='vertical',
            spacing=dp(10),
            padding=dp(15)
        )
        
        # Header
        header = MDBoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(60),
            spacing=dp(10)
        )
        
        back_btn = MDIconButton(
            icon="arrow-left",
            theme_text_color="Primary",
            on_release=self.go_back
        )
        
        title = MDLabel(
            text="Employee Management",
            theme_text_color="Primary",
            font_style="H4",
            bold=True
        )
        
        add_btn = MDRaisedButton(
            text="Add Employee",
            size_hint_x=None,
            width=dp(150),
            on_release=self.show_add_dialog
        )
        
        refresh_btn = MDIconButton(
            icon="refresh",
            on_release=lambda x: self.load_employees()
        )
        
        header.add_widget(back_btn)
        header.add_widget(title)
        header.add_widget(BoxLayout())  # Spacer
        header.add_widget(refresh_btn)
        header.add_widget(add_btn)
        
        # Employee list
        scroll = MDScrollView()
        self.employee_list = MDList()
        scroll.add_widget(self.employee_list)
        
        main_layout.add_widget(header)
        main_layout.add_widget(scroll)
        
        self.add_widget(main_layout)
        
        self.load_employees()
    
    def load_employees(self):
        """Load employees from database"""
        self.employee_list.clear_widgets()
        session = self.db.get_session()
        try:
            employees = session.query(Employee).order_by(Employee.created_at.desc()).all()
            
            if not employees:
                item = OneLineListItem(text="No employees found")
                self.employee_list.add_widget(item)
            else:
                for emp in employees:
                    item = self.create_employee_item(emp)
                    self.employee_list.add_widget(item)
        finally:
            session.close()
    
    def create_employee_item(self, employee):
        """Create employee list item"""
        card = MDCard(
            padding=dp(15),
            spacing=dp(10),
            size_hint_y=None,
            height=dp(100),
            elevation=2,
            radius=[5, 5, 5, 5]
        )
        
        layout = MDBoxLayout(
            orientation='horizontal',
            spacing=dp(15)
        )
        
        # Employee info
        info_layout = MDBoxLayout(
            orientation='vertical',
            spacing=dp(5),
            size_hint_x=0.7
        )
        
        name_label = MDLabel(
            text=f"{employee.first_name} {employee.last_name} ({employee.employee_id})",
            theme_text_color="Primary",
            font_style="H6",
            bold=True
        )
        
        details_label = MDLabel(
            text=f"{employee.position} | {employee.department.name if employee.department else 'No Department'} | {format_currency(employee.salary)}",
            theme_text_color="Secondary",
            font_style="Body2"
        )
        
        status_label = MDLabel(
            text=f"Status: {employee.status}",
            theme_text_color="Secondary",
            font_style="Caption"
        )
        
        info_layout.add_widget(name_label)
        info_layout.add_widget(details_label)
        info_layout.add_widget(status_label)
        
        # Action buttons
        action_layout = MDBoxLayout(
            orientation='horizontal',
            spacing=dp(5),
            size_hint_x=0.3
        )
        
        edit_btn = MDIconButton(
            icon="pencil",
            theme_text_color="Primary",
            on_release=lambda x, e=employee: self.show_edit_dialog(e)
        )
        
        delete_btn = MDIconButton(
            icon="delete",
            theme_text_color="Error",
            on_release=lambda x, e=employee: self.delete_employee(e)
        )
        
        action_layout.add_widget(edit_btn)
        action_layout.add_widget(delete_btn)
        action_layout.add_widget(BoxLayout())  # Spacer
        
        layout.add_widget(info_layout)
        layout.add_widget(action_layout)
        
        card.add_widget(layout)
        return card
    
    def show_add_dialog(self, instance):
        """Show add employee dialog"""
        self.current_employee = None
        self.show_employee_dialog()
    
    def show_edit_dialog(self, employee):
        """Show edit employee dialog"""
        self.current_employee = employee
        self.show_employee_dialog()
    
    def show_employee_dialog(self):
        """Show employee form dialog"""
        session = self.db.get_session()
        try:
            departments = session.query(Department).all()
            dept_choices = [d.name for d in departments]
            
            # Create form fields
            content = MDBoxLayout(
                orientation='vertical',
                spacing=dp(15),
                size_hint_y=None,
                height=dp(600)
            )
            
            scroll = MDScrollView()
            form = MDBoxLayout(
                orientation='vertical',
                spacing=dp(10),
                size_hint_y=None,
                adaptive_height=True
            )
            
            self.emp_id_field = MDTextField(
                hint_text="Employee ID",
                mode="fill",
                size_hint_y=None,
                height=dp(60)
            )
            
            self.first_name_field = MDTextField(
                hint_text="First Name",
                mode="fill",
                size_hint_y=None,
                height=dp(60)
            )
            
            self.last_name_field = MDTextField(
                hint_text="Last Name",
                mode="fill",
                size_hint_y=None,
                height=dp(60)
            )
            
            self.email_field = MDTextField(
                hint_text="Email",
                mode="fill",
                size_hint_y=None,
                height=dp(60)
            )
            
            self.phone_field = MDTextField(
                hint_text="Phone",
                mode="fill",
                size_hint_y=None,
                height=dp(60)
            )
            
            self.position_field = MDTextField(
                hint_text="Position",
                mode="fill",
                size_hint_y=None,
                height=dp(60)
            )
            
            self.salary_field = MDTextField(
                hint_text="Salary",
                mode="fill",
                size_hint_y=None,
                height=dp(60)
            )
            
            self.hire_date_field = MDTextField(
                hint_text="Hire Date (YYYY-MM-DD)",
                mode="fill",
                size_hint_y=None,
                height=dp(60)
            )
            
            # Populate if editing
            if self.current_employee:
                self.emp_id_field.text = self.current_employee.employee_id
                self.first_name_field.text = self.current_employee.first_name
                self.last_name_field.text = self.current_employee.last_name
                self.email_field.text = self.current_employee.email
                self.phone_field.text = self.current_employee.phone or ""
                self.position_field.text = self.current_employee.position
                self.salary_field.text = str(self.current_employee.salary)
                self.hire_date_field.text = format_date(self.current_employee.hire_date)
                self.emp_id_field.disabled = True
            
            form.add_widget(self.emp_id_field)
            form.add_widget(self.first_name_field)
            form.add_widget(self.last_name_field)
            form.add_widget(self.email_field)
            form.add_widget(self.phone_field)
            form.add_widget(self.position_field)
            form.add_widget(self.salary_field)
            form.add_widget(self.hire_date_field)
            
            scroll.add_widget(form)
            content.add_widget(scroll)
            
            self.dialog = MDDialog(
                title="Add Employee" if not self.current_employee else "Edit Employee",
                type="custom",
                content_cls=content,
                buttons=[
                    MDFlatButton(
                        text="CANCEL",
                        on_release=self.close_dialog
                    ),
                    MDRaisedButton(
                        text="SAVE",
                        on_release=self.save_employee
                    )
                ],
                size_hint=(0.9, 0.9)
            )
            self.dialog.open()
        finally:
            session.close()
    
    def save_employee(self, instance):
        """Save employee"""
        session = self.db.get_session()
        try:
            if self.current_employee:
                # Update existing
                emp = self.current_employee
                emp.first_name = self.first_name_field.text
                emp.last_name = self.last_name_field.text
                emp.email = self.email_field.text
                emp.phone = self.phone_field.text
                emp.position = self.position_field.text
                emp.salary = float(self.salary_field.text)
                emp.hire_date = datetime.strptime(self.hire_date_field.text, "%Y-%m-%d").date()
            else:
                # Create new
                emp_id = self.emp_id_field.text or generate_employee_id(session)
                emp = Employee(
                    employee_id=emp_id,
                    first_name=self.first_name_field.text,
                    last_name=self.last_name_field.text,
                    email=self.email_field.text,
                    phone=self.phone_field.text,
                    position=self.position_field.text,
                    salary=float(self.salary_field.text),
                    hire_date=datetime.strptime(self.hire_date_field.text, "%Y-%m-%d").date(),
                    status='active'
                )
                session.add(emp)
            
            session.commit()
            self.close_dialog(None)
            self.load_employees()
        except Exception as e:
            session.rollback()
            print(f"Error saving employee: {e}")
        finally:
            session.close()
    
    def delete_employee(self, employee):
        """Delete employee"""
        session = self.db.get_session()
        try:
            session.delete(employee)
            session.commit()
            self.load_employees()
        except Exception as e:
            session.rollback()
            print(f"Error deleting employee: {e}")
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
        self.load_employees()
