"""
Reports and Analytics Screen - Clean Responsive Design
"""
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.button import MDIconButton
from kivymd.uix.label import MDLabel
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.card import MDCard
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.gridlayout import MDGridLayout
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.core.window import Window
from kivy.clock import Clock
from datetime import date, timedelta
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from database import DatabaseManager
from models import Employee, Department, Attendance, Leave, Payroll, PerformanceReview
from utils import format_currency


class ReportsScreen(MDScreen):
    """Clean responsive reports screen"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'reports'
        self.db = DatabaseManager()
        self.build_ui()
        Window.bind(on_resize=self.on_window_resize)
    
    def on_window_resize(self, window, width, height):
        """Handle window resize"""
        Clock.unschedule(self._do_layout_update)
        Clock.schedule_once(self._do_layout_update, 0.15)
    
    def _do_layout_update(self, dt):
        """Rebuild content on resize"""
        if hasattr(self, 'content_area'):
            self.content_area.clear_widgets()
            self.build_content()
    
    def build_ui(self):
        """Build reports UI"""
        main_layout = MDBoxLayout(
            orientation='vertical',
            md_bg_color=(0.95, 0.96, 0.98, 1)
        )
        
        # Header
        header = MDCard(
            size_hint_y=None,
            height=dp(100),
            elevation=0,
            radius=[0, 0, 0, 0],
            md_bg_color=(0.12, 0.46, 0.70, 1),
            padding=[dp(15), dp(15), dp(15), dp(15)]
        )
        
        header_content = MDBoxLayout(orientation='horizontal')
        
        back_btn = MDIconButton(
            icon="arrow-left",
            theme_text_color="Custom",
            text_color=(1, 1, 1, 1),
            on_release=self.go_back
        )
        
        title_box = MDBoxLayout(orientation='vertical', size_hint_x=0.85)
        
        title = MDLabel(
            text="Reports & Analytics",
            font_style="H4",
            bold=True,
            theme_text_color="Custom",
            text_color=(1, 1, 1, 1)
        )
        
        subtitle = MDLabel(
            text="Comprehensive insights and statistics",
            font_style="Body2",
            theme_text_color="Custom",
            text_color=(1, 1, 1, 0.85)
        )
        
        title_box.add_widget(title)
        title_box.add_widget(subtitle)
        
        refresh_btn = MDIconButton(
            icon="refresh",
            theme_text_color="Custom",
            text_color=(1, 1, 1, 1),
            on_release=lambda x: self.load_reports()
        )
        
        header_content.add_widget(back_btn)
        header_content.add_widget(title_box)
        header_content.add_widget(refresh_btn)
        header.add_widget(header_content)
        
        # Scrollable content
        scroll = MDScrollView()
        self.content_area = MDBoxLayout(
            orientation='vertical',
            size_hint_y=None,
            padding=[dp(15), dp(15), dp(15), dp(15)],
            spacing=dp(15)
        )
        self.content_area.bind(minimum_height=self.content_area.setter('height'))
        
        self.build_content()
        
        scroll.add_widget(self.content_area)
        
        main_layout.add_widget(header)
        main_layout.add_widget(scroll)
        
        self.add_widget(main_layout)
    
    def build_content(self):
        """Build content sections"""
        width = Window.width
        
        # === SUMMARY CARDS ===
        summary_section = MDBoxLayout(
            orientation='vertical',
            size_hint_y=None,
            spacing=dp(10)
        )
        
        summary_title = MDLabel(
            text="Key Metrics",
            font_style="H5",
            bold=True,
            theme_text_color="Primary",
            size_hint_y=None,
            height=dp(35)
        )
        
        # Responsive grid
        if width < 600:
            cols = 1
        elif width < 900:
            cols = 2
        else:
            cols = 3
        
        rows = (3 + cols - 1) // cols
        grid_height = rows * dp(100) + (rows - 1) * dp(10)
        
        self.summary_grid = MDGridLayout(
            cols=cols,
            size_hint_y=None,
            height=grid_height,
            spacing=dp(10)
        )
        
        summary_section.add_widget(summary_title)
        summary_section.add_widget(self.summary_grid)
        summary_section.height = dp(35) + grid_height + dp(10)
        
        # === EMPLOYEE STATS ===
        self.employee_card = MDCard(
            size_hint_y=None,
            elevation=1,
            radius=[dp(12)],
            md_bg_color=(1, 1, 1, 1),
            padding=[dp(20), dp(15), dp(20), dp(15)]
        )
        
        self.employee_content = MDBoxLayout(
            orientation='vertical',
            size_hint_y=None,
            spacing=dp(8)
        )
        self.employee_content.bind(minimum_height=self.employee_content.setter('height'))
        
        self.employee_card.add_widget(self.employee_content)
        
        # === ATTENDANCE STATS ===
        self.attendance_card = MDCard(
            size_hint_y=None,
            elevation=1,
            radius=[dp(12)],
            md_bg_color=(1, 1, 1, 1),
            padding=[dp(20), dp(15), dp(20), dp(15)]
        )
        
        self.attendance_content = MDBoxLayout(
            orientation='vertical',
            size_hint_y=None,
            spacing=dp(10)
        )
        self.attendance_content.bind(minimum_height=self.attendance_content.setter('height'))
        
        self.attendance_card.add_widget(self.attendance_content)
        
        # === PAYROLL STATS ===
        self.payroll_card = MDCard(
            size_hint_y=None,
            elevation=1,
            radius=[dp(12)],
            md_bg_color=(1, 1, 1, 1),
            padding=[dp(20), dp(15), dp(20), dp(15)]
        )
        
        self.payroll_content = MDBoxLayout(
            orientation='vertical',
            size_hint_y=None,
            spacing=dp(10)
        )
        self.payroll_content.bind(minimum_height=self.payroll_content.setter('height'))
        
        self.payroll_card.add_widget(self.payroll_content)
        
        # Add sections
        self.content_area.add_widget(summary_section)
        self.content_area.add_widget(self.employee_card)
        self.content_area.add_widget(self.attendance_card)
        self.content_area.add_widget(self.payroll_card)
        
        # Load data
        self.load_reports()
    
    def create_metric_card(self, title, value, icon, color):
        """Create a metric card"""
        card = MDCard(
            size_hint=(1, None),
            height=dp(100),
            elevation=2,
            radius=[dp(12)],
            md_bg_color=color,
            padding=[dp(15), dp(15), dp(15), dp(15)]
        )
        
        content = MDBoxLayout(orientation='vertical', spacing=dp(5))
        
        top_row = MDBoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(45)
        )
        
        icon_widget = MDIconButton(
            icon=icon,
            theme_text_color="Custom",
            text_color=(1, 1, 1, 1),
            disabled=True
        )
        
        value_label = MDLabel(
            text=str(value),
            font_style="H4",
            bold=True,
            theme_text_color="Custom",
            text_color=(1, 1, 1, 1),
            halign="right"
        )
        
        top_row.add_widget(icon_widget)
        top_row.add_widget(value_label)
        
        title_label = MDLabel(
            text=title,
            font_style="Body2",
            theme_text_color="Custom",
            text_color=(1, 1, 1, 0.9),
            size_hint_y=None,
            height=dp(25)
        )
        
        content.add_widget(top_row)
        content.add_widget(title_label)
        card.add_widget(content)
        
        return card
    
    def load_reports(self):
        """Load all report data"""
        session = self.db.get_session()
        try:
            # Summary metrics
            total_employees = session.query(Employee).filter_by(status='active').count()
            total_departments = session.query(Department).count()
            total_payroll = session.query(Payroll).filter_by(status='processed').count()
            
            self.summary_grid.clear_widgets()
            
            self.summary_grid.add_widget(
                self.create_metric_card("Total Employees", total_employees, "account-group", (0.12, 0.46, 0.70, 1))
            )
            self.summary_grid.add_widget(
                self.create_metric_card("Departments", total_departments, "office-building", (0.15, 0.68, 0.38, 1))
            )
            self.summary_grid.add_widget(
                self.create_metric_card("Processed Payrolls", total_payroll, "cash-multiple", (0.96, 0.65, 0.14, 1))
            )
            
            # Employee stats
            self.load_employee_stats(session)
            
            # Attendance stats
            self.load_attendance_stats(session)
            
            # Payroll stats
            self.load_payroll_stats(session)
            
        finally:
            session.close()
    
    def load_employee_stats(self, session):
        """Load employee statistics"""
        self.employee_content.clear_widgets()
        
        # Header
        header = MDBoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(40)
        )
        
        icon = MDIconButton(
            icon="account-group",
            theme_text_color="Primary",
            disabled=True,
            size_hint_x=None,
            width=dp(40)
        )
        
        title = MDLabel(
            text="Employee Statistics",
            font_style="H6",
            bold=True,
            theme_text_color="Primary"
        )
        
        header.add_widget(icon)
        header.add_widget(title)
        self.employee_content.add_widget(header)
        
        # Divider
        divider = MDBoxLayout(
            size_hint_y=None,
            height=dp(1),
            md_bg_color=(0.9, 0.9, 0.9, 1)
        )
        self.employee_content.add_widget(divider)
        
        employees = session.query(Employee).filter_by(status='active').all()
        
        # Department breakdown
        dept_stats = {}
        for emp in employees:
            dept_name = emp.department.name if emp.department else "No Department"
            dept_stats[dept_name] = dept_stats.get(dept_name, 0) + 1
        
        breakdown_title = MDLabel(
            text="Department Breakdown",
            font_style="Body1",
            bold=True,
            theme_text_color="Primary",
            size_hint_y=None,
            height=dp(30)
        )
        self.employee_content.add_widget(breakdown_title)
        
        for dept_name, count in sorted(dept_stats.items()):
            row = MDBoxLayout(
                orientation='horizontal',
                size_hint_y=None,
                height=dp(30)
            )
            
            name_label = MDLabel(
                text=f"• {dept_name}",
                font_style="Body2",
                theme_text_color="Secondary",
                size_hint_x=0.7
            )
            
            count_label = MDLabel(
                text=f"{count} employees",
                font_style="Body2",
                bold=True,
                theme_text_color="Primary",
                halign="right",
                size_hint_x=0.3
            )
            
            row.add_widget(name_label)
            row.add_widget(count_label)
            self.employee_content.add_widget(row)
        
        # Average salary
        if employees:
            avg_salary = sum(emp.salary for emp in employees) / len(employees)
            
            divider2 = MDBoxLayout(
                size_hint_y=None,
                height=dp(1),
                md_bg_color=(0.9, 0.9, 0.9, 1)
            )
            self.employee_content.add_widget(divider2)
            
            salary_row = MDBoxLayout(
                orientation='vertical',
                size_hint_y=None,
                height=dp(50),
                spacing=dp(2)
            )
            
            salary_label = MDLabel(
                text="Average Salary",
                font_style="Caption",
                theme_text_color="Secondary",
                size_hint_y=None,
                height=dp(20)
            )
            
            salary_value = MDLabel(
                text=format_currency(avg_salary),
                font_style="H6",
                bold=True,
                theme_text_color="Primary",
                size_hint_y=None,
                height=dp(30)
            )
            
            salary_row.add_widget(salary_label)
            salary_row.add_widget(salary_value)
            self.employee_content.add_widget(salary_row)
        
        # Update card height
        Clock.schedule_once(lambda dt: self._update_card_height(self.employee_card, self.employee_content), 0.1)
    
    def load_attendance_stats(self, session):
        """Load attendance statistics"""
        self.attendance_content.clear_widgets()
        
        # Header
        header = MDBoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(40)
        )
        
        icon = MDIconButton(
            icon="clock-outline",
            theme_text_color="Primary",
            disabled=True,
            size_hint_x=None,
            width=dp(40)
        )
        
        title = MDLabel(
            text="Attendance Report (Last 30 Days)",
            font_style="H6",
            bold=True,
            theme_text_color="Primary"
        )
        
        header.add_widget(icon)
        header.add_widget(title)
        self.attendance_content.add_widget(header)
        
        # Divider
        divider = MDBoxLayout(
            size_hint_y=None,
            height=dp(1),
            md_bg_color=(0.9, 0.9, 0.9, 1)
        )
        self.attendance_content.add_widget(divider)
        
        # Get data
        thirty_days_ago = date.today() - timedelta(days=30)
        records = session.query(Attendance).filter(Attendance.date >= thirty_days_ago).all()
        
        present = len([a for a in records if a.status == 'present'])
        absent = len([a for a in records if a.status == 'absent'])
        late = len([a for a in records if a.status == 'late'])
        total = len(records)
        
        # Stats grid
        width = Window.width
        cols = 2 if width < 600 else 4
        rows = (4 + cols - 1) // cols
        grid_height = rows * dp(70) + (rows - 1) * dp(10)
        
        stats_grid = MDGridLayout(
            cols=cols,
            size_hint_y=None,
            height=grid_height,
            spacing=dp(10)
        )
        
        stats_grid.add_widget(self._create_stat_box("Present", str(present), (0.15, 0.68, 0.38, 1)))
        stats_grid.add_widget(self._create_stat_box("Absent", str(absent), (0.84, 0.30, 0.58, 1)))
        stats_grid.add_widget(self._create_stat_box("Late", str(late), (0.96, 0.65, 0.14, 1)))
        stats_grid.add_widget(self._create_stat_box("Total", str(total), (0.12, 0.46, 0.70, 1)))
        
        self.attendance_content.add_widget(stats_grid)
        
        # Update card height
        Clock.schedule_once(lambda dt: self._update_card_height(self.attendance_card, self.attendance_content), 0.1)
    
    def _create_stat_box(self, label, value, color):
        """Create a stat box"""
        box = MDCard(
            size_hint=(1, None),
            height=dp(70),
            elevation=1,
            radius=[dp(8)],
            md_bg_color=color,
            padding=[dp(10), dp(10), dp(10), dp(10)]
        )
        
        content = MDBoxLayout(orientation='vertical', spacing=dp(2))
        
        value_label = MDLabel(
            text=value,
            font_style="H5",
            bold=True,
            theme_text_color="Custom",
            text_color=(1, 1, 1, 1),
            halign="center"
        )
        
        label_text = MDLabel(
            text=label,
            font_style="Caption",
            theme_text_color="Custom",
            text_color=(1, 1, 1, 0.9),
            halign="center"
        )
        
        content.add_widget(value_label)
        content.add_widget(label_text)
        box.add_widget(content)
        
        return box
    
    def load_payroll_stats(self, session):
        """Load payroll statistics"""
        self.payroll_content.clear_widgets()
        
        # Header
        header = MDBoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(40)
        )
        
        icon = MDIconButton(
            icon="cash",
            theme_text_color="Primary",
            disabled=True,
            size_hint_x=None,
            width=dp(40)
        )
        
        title = MDLabel(
            text="Payroll Summary",
            font_style="H6",
            bold=True,
            theme_text_color="Primary"
        )
        
        header.add_widget(icon)
        header.add_widget(title)
        self.payroll_content.add_widget(header)
        
        # Divider
        divider = MDBoxLayout(
            size_hint_y=None,
            height=dp(1),
            md_bg_color=(0.9, 0.9, 0.9, 1)
        )
        self.payroll_content.add_widget(divider)
        
        payrolls = session.query(Payroll).filter_by(status='processed').all()
        
        if payrolls:
            total_paid = sum(p.net_salary for p in payrolls)
            avg_payroll = total_paid / len(payrolls)
            total_tax = sum(p.tax for p in payrolls)
            
            # Total paid highlight
            total_section = MDBoxLayout(
                orientation='vertical',
                size_hint_y=None,
                height=dp(60),
                spacing=dp(2)
            )
            
            total_label = MDLabel(
                text="Total Paid",
                font_style="Caption",
                theme_text_color="Secondary",
                size_hint_y=None,
                height=dp(20)
            )
            
            total_value = MDLabel(
                text=format_currency(total_paid),
                font_style="H5",
                bold=True,
                theme_text_color="Primary",
                size_hint_y=None,
                height=dp(35)
            )
            
            total_section.add_widget(total_label)
            total_section.add_widget(total_value)
            self.payroll_content.add_widget(total_section)
            
            # Divider
            divider2 = MDBoxLayout(
                size_hint_y=None,
                height=dp(1),
                md_bg_color=(0.9, 0.9, 0.9, 1)
            )
            self.payroll_content.add_widget(divider2)
            
            # Stats grid
            width = Window.width
            cols = 1 if width < 500 else 3
            rows = (3 + cols - 1) // cols
            grid_height = rows * dp(60) + (rows - 1) * dp(10)
            
            stats_grid = MDGridLayout(
                cols=cols,
                size_hint_y=None,
                height=grid_height,
                spacing=dp(10)
            )
            
            stats_grid.add_widget(self._create_info_box("Average Payroll", format_currency(avg_payroll)))
            stats_grid.add_widget(self._create_info_box("Total Tax", format_currency(total_tax)))
            stats_grid.add_widget(self._create_info_box("Payrolls Processed", str(len(payrolls))))
            
            self.payroll_content.add_widget(stats_grid)
        else:
            no_data = MDLabel(
                text="No payroll data available",
                theme_text_color="Secondary",
                halign="center",
                size_hint_y=None,
                height=dp(50)
            )
            self.payroll_content.add_widget(no_data)
        
        # Update card height
        Clock.schedule_once(lambda dt: self._update_card_height(self.payroll_card, self.payroll_content), 0.1)
    
    def _create_info_box(self, label, value):
        """Create an info box"""
        box = MDCard(
            size_hint=(1, None),
            height=dp(60),
            elevation=1,
            radius=[dp(8)],
            md_bg_color=(0.97, 0.97, 0.98, 1),
            padding=[dp(12), dp(8), dp(12), dp(8)]
        )
        
        content = MDBoxLayout(orientation='vertical', spacing=dp(2))
        
        label_text = MDLabel(
            text=label,
            font_style="Caption",
            theme_text_color="Secondary",
            size_hint_y=None,
            height=dp(18)
        )
        
        value_label = MDLabel(
            text=value,
            font_style="Body1",
            bold=True,
            theme_text_color="Primary",
            size_hint_y=None,
            height=dp(25)
        )
        
        content.add_widget(label_text)
        content.add_widget(value_label)
        box.add_widget(content)
        
        return box
    
    def _update_card_height(self, card, content):
        """Update card height based on content"""
        if content.height > 0:
            card.height = content.height + dp(30)
    
    def go_back(self, instance):
        """Navigate back to dashboard"""
        app = MDApp.get_running_app()
        app.root.current = 'dashboard'
    
    def on_enter(self):
        """Called when screen is entered"""
        Clock.schedule_once(lambda dt: self.load_reports(), 0.1)
