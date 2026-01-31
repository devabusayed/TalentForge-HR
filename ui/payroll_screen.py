"""
Payroll Management Screen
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
from datetime import date, datetime, timedelta
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from database import DatabaseManager
from models import Payroll, Employee
from utils import format_date, format_currency


class PayrollScreen(MDScreen):
    """Payroll management screen"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'payroll'
        self.db = DatabaseManager()
        self.dialog = None
        self.build_ui()
    
    def build_ui(self):
        """Build payroll UI"""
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
            text="Payroll Management",
            theme_text_color="Primary",
            font_style="H4",
            bold=True
        )
        
        process_btn = MDRaisedButton(
            text="Process Payroll",
            size_hint_x=None,
            width=dp(160),
            on_release=self.show_process_dialog
        )
        
        header.add_widget(back_btn)
        header.add_widget(title)
        header.add_widget(BoxLayout())
        header.add_widget(process_btn)
        
        # Payroll list
        scroll = MDScrollView()
        self.payroll_list = MDBoxLayout(
            orientation='vertical',
            spacing=dp(10),
            size_hint_y=None,
            adaptive_height=True
        )
        scroll.add_widget(self.payroll_list)
        
        main_layout.add_widget(header)
        main_layout.add_widget(scroll)
        
        self.add_widget(main_layout)
        
        self.load_payrolls()
    
    def load_payrolls(self):
        """Load payroll records"""
        self.payroll_list.clear_widgets()
        session = self.db.get_session()
        try:
            payrolls = session.query(Payroll).order_by(Payroll.created_at.desc()).all()
            
            if not payrolls:
                card = MDCard(
                    padding=dp(20),
                    size_hint_y=None,
                    height=dp(80)
                )
                label = MDLabel(
                    text="No payroll records found",
                    halign="center"
                )
                card.add_widget(label)
                self.payroll_list.add_widget(card)
            else:
                for payroll in payrolls:
                    card = self.create_payroll_card(payroll)
                    self.payroll_list.add_widget(card)
        finally:
            session.close()
    
    def create_payroll_card(self, payroll):
        """Create payroll card"""
        card = MDCard(
            padding=dp(20),
            size_hint_y=None,
            height=dp(180),
            elevation=3,
            radius=[10, 10, 10, 10]
        )
        
        layout = MDBoxLayout(
            orientation='vertical',
            spacing=dp(10)
        )
        
        emp_name = f"{payroll.employee.first_name} {payroll.employee.last_name}"
        name_label = MDLabel(
            text=emp_name,
            theme_text_color="Primary",
            font_style="H5",
            bold=True
        )
        
        period = f"{format_date(payroll.pay_period_start)} to {format_date(payroll.pay_period_end)}"
        period_label = MDLabel(
            text=period,
            theme_text_color="Secondary",
            font_style="Body2"
        )
        
        # Breakdown
        breakdown = MDBoxLayout(
            orientation='horizontal',
            spacing=dp(10)
        )
        
        left_col = MDBoxLayout(
            orientation='vertical',
            spacing=dp(5),
            size_hint_x=0.5
        )
        
        right_col = MDBoxLayout(
            orientation='vertical',
            spacing=dp(5),
            size_hint_x=0.5
        )
        
        left_col.add_widget(MDLabel(
            text=f"Base: {format_currency(payroll.base_salary)}",
            theme_text_color="Secondary",
            font_style="Caption"
        ))
        left_col.add_widget(MDLabel(
            text=f"Overtime: {format_currency(payroll.overtime_pay)}",
            theme_text_color="Secondary",
            font_style="Caption"
        ))
        left_col.add_widget(MDLabel(
            text=f"Bonuses: {format_currency(payroll.bonuses)}",
            theme_text_color="Secondary",
            font_style="Caption"
        ))
        
        right_col.add_widget(MDLabel(
            text=f"Deductions: {format_currency(payroll.deductions)}",
            theme_text_color="Secondary",
            font_style="Caption"
        ))
        right_col.add_widget(MDLabel(
            text=f"Tax: {format_currency(payroll.tax)}",
            theme_text_color="Secondary",
            font_style="Caption"
        ))
        right_col.add_widget(MDLabel(
            text=f"Net: {format_currency(payroll.net_salary)}",
            theme_text_color="Primary",
            font_style="H6",
            bold=True
        ))
        
        breakdown.add_widget(left_col)
        breakdown.add_widget(right_col)
        
        status_label = MDLabel(
            text=f"Status: {payroll.status.upper()}",
            theme_text_color="Primary",
            font_style="Body1",
            bold=True
        )
        
        layout.add_widget(name_label)
        layout.add_widget(period_label)
        layout.add_widget(breakdown)
        layout.add_widget(status_label)
        
        card.add_widget(layout)
        return card
    
    def show_process_dialog(self, instance):
        """Show process payroll dialog"""
        session = self.db.get_session()
        try:
            employees = session.query(Employee).filter_by(status='active').all()
            
            content = MDBoxLayout(
                orientation='vertical',
                spacing=dp(15),
                size_hint_y=None,
                height=dp(400)
            )
            
            self.employee_field = MDTextField(
                hint_text="Employee (using first employee)",
                mode="fill",
                size_hint_y=None,
                height=dp(60),
                disabled=True
            )
            
            self.period_start_field = MDTextField(
                hint_text="Period Start (YYYY-MM-DD)",
                mode="fill",
                size_hint_y=None,
                height=dp(60)
            )
            
            self.period_end_field = MDTextField(
                hint_text="Period End (YYYY-MM-DD)",
                mode="fill",
                size_hint_y=None,
                height=dp(60)
            )
            
            self.overtime_field = MDTextField(
                hint_text="Overtime Hours",
                mode="fill",
                size_hint_y=None,
                height=dp(60)
            )
            
            self.bonuses_field = MDTextField(
                hint_text="Bonuses",
                mode="fill",
                size_hint_y=None,
                height=dp(60)
            )
            
            if employees:
                self.employee_field.text = f"{employees[0].first_name} {employees[0].last_name}"
            
            content.add_widget(self.employee_field)
            content.add_widget(self.period_start_field)
            content.add_widget(self.period_end_field)
            content.add_widget(self.overtime_field)
            content.add_widget(self.bonuses_field)
            
            self.dialog = MDDialog(
                title="Process Payroll",
                type="custom",
                content_cls=content,
                buttons=[
                    MDFlatButton(
                        text="CANCEL",
                        on_release=self.close_dialog
                    ),
                    MDRaisedButton(
                        text="PROCESS",
                        on_release=lambda x: self.process_payroll(employees[0] if employees else None)
                    )
                ]
            )
            self.dialog.open()
        finally:
            session.close()
    
    def process_payroll(self, employee):
        """Process payroll for employee"""
        if not employee:
            return
        
        session = self.db.get_session()
        try:
            period_start = datetime.strptime(self.period_start_field.text, "%Y-%m-%d").date()
            period_end = datetime.strptime(self.period_end_field.text, "%Y-%m-%d").date()
            
            base_salary = employee.salary
            overtime_hours = float(self.overtime_field.text or 0)
            overtime_rate = base_salary / 160  # Assuming 160 hours per month
            overtime_pay = overtime_hours * overtime_rate * 1.5  # 1.5x for overtime
            bonuses = float(self.bonuses_field.text or 0)
            
            # Simple tax calculation (15%)
            gross = base_salary + overtime_pay + bonuses
            tax = gross * 0.15
            deductions = 0  # Could add insurance, etc.
            net_salary = gross - tax - deductions
            
            payroll = Payroll(
                employee_id=employee.id,
                pay_period_start=period_start,
                pay_period_end=period_end,
                base_salary=base_salary,
                overtime_hours=overtime_hours,
                overtime_pay=overtime_pay,
                bonuses=bonuses,
                deductions=deductions,
                tax=tax,
                net_salary=net_salary,
                status='processed'
            )
            
            session.add(payroll)
            session.commit()
            self.close_dialog(None)
            self.load_payrolls()
        except Exception as e:
            session.rollback()
            print(f"Error processing payroll: {e}")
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
        self.load_payrolls()
