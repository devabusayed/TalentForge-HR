"""
Main Dashboard Screen - Clean Responsive Design
"""
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.button import MDRaisedButton, MDIconButton
from kivymd.uix.label import MDLabel
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.card import MDCard
from kivymd.uix.gridlayout import MDGridLayout
from kivymd.uix.scrollview import MDScrollView
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.core.window import Window
from kivy.clock import Clock
from datetime import datetime
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from database import DatabaseManager
from models import Employee, Department, Attendance, Leave, Payroll


class DashboardScreen(MDScreen):
    """Clean responsive dashboard"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'dashboard'
        self.db = DatabaseManager()
        self.stats_cards = []
        self.stats_data = [
            ("Total Employees", "account-group", (0.12, 0.46, 0.70, 1)),
            ("Departments", "office-building", (0.15, 0.68, 0.38, 1)),
            ("On Leave", "calendar-clock", (0.96, 0.65, 0.14, 1)),
            ("Pending Payroll", "cash-multiple", (0.84, 0.30, 0.58, 1))
        ]
        self.actions_data = [
            ("Employees", "account-group", "employees", (0.12, 0.46, 0.70, 1)),
            ("Departments", "office-building", "departments", (0.15, 0.68, 0.38, 1)),
            ("Attendance", "clock-outline", "attendance", (0.96, 0.65, 0.14, 1)),
            ("Leave", "calendar", "leaves", (0.84, 0.30, 0.58, 1)),
            ("Payroll", "cash", "payroll", (0.50, 0.40, 0.90, 1)),
            ("Performance", "chart-line", "performance", (0.30, 0.80, 0.70, 1)),
            ("Reports", "file-chart", "reports", (0.90, 0.50, 0.30, 1)),
        ]
        self.build_ui()
        Window.bind(on_resize=self.on_window_resize)
    
    def on_window_resize(self, window, width, height):
        """Handle window resize"""
        Clock.unschedule(self._do_layout_update)
        Clock.schedule_once(self._do_layout_update, 0.15)
    
    def _do_layout_update(self, dt):
        """Rebuild the content area on resize"""
        if hasattr(self, 'content_area'):
            self.content_area.clear_widgets()
            self.build_content()
            self.refresh_data()
    
    def build_ui(self):
        """Build dashboard UI"""
        main_layout = MDBoxLayout(
            orientation='vertical',
            md_bg_color=(0.95, 0.96, 0.98, 1)
        )
        
        # Header
        header = MDCard(
            size_hint_y=None,
            height=dp(120),
            elevation=0,
            radius=[0, 0, 0, 0],
            md_bg_color=(0.12, 0.46, 0.70, 1),
            padding=[dp(20), dp(15), dp(20), dp(15)]
        )
        
        header_content = MDBoxLayout(orientation='horizontal')
        
        title_box = MDBoxLayout(orientation='vertical', size_hint_x=0.85)
        
        app_title = MDLabel(
            text="TalentForge HR",
            font_style="H4",
            bold=True,
            theme_text_color="Custom",
            text_color=(1, 1, 1, 1)
        )
        
        hour = datetime.now().hour
        greeting = "Good Morning" if hour < 12 else ("Good Afternoon" if hour < 17 else "Good Evening")
        
        subtitle = MDLabel(
            text=f"{greeting}! Here's your overview",
            font_style="Body1",
            theme_text_color="Custom",
            text_color=(1, 1, 1, 0.85)
        )
        
        title_box.add_widget(app_title)
        title_box.add_widget(subtitle)
        
        logout_btn = MDIconButton(
            icon="logout",
            theme_text_color="Custom",
            text_color=(1, 1, 1, 1),
            on_release=self.logout
        )
        
        header_content.add_widget(title_box)
        header_content.add_widget(logout_btn)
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
        self.refresh_data()
    
    def build_content(self):
        """Build content sections"""
        width = Window.width
        
        # === STATS SECTION ===
        stats_section = MDBoxLayout(
            orientation='vertical',
            size_hint_y=None,
            spacing=dp(10)
        )
        
        stats_header = MDBoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(40)
        )
        
        stats_title = MDLabel(
            text="Key Metrics",
            font_style="H5",
            bold=True,
            theme_text_color="Primary"
        )
        
        refresh_btn = MDIconButton(
            icon="refresh",
            theme_text_color="Primary",
            on_release=lambda x: self.refresh_data()
        )
        
        stats_header.add_widget(stats_title)
        stats_header.add_widget(BoxLayout())
        stats_header.add_widget(refresh_btn)
        
        # Stats grid - responsive columns
        if width < 600:
            stats_cols = 1
        elif width < 900:
            stats_cols = 2
        else:
            stats_cols = 4
        
        stats_rows = (len(self.stats_data) + stats_cols - 1) // stats_cols
        stats_height = stats_rows * dp(110) + (stats_rows - 1) * dp(10)
        
        self.stats_grid = MDGridLayout(
            cols=stats_cols,
            size_hint_y=None,
            height=stats_height,
            spacing=dp(10)
        )
        
        self.stats_cards = []
        for title, icon, color in self.stats_data:
            card = self.create_stat_card(title, icon, color)
            self.stats_grid.add_widget(card)
            self.stats_cards.append(card)
        
        stats_section.add_widget(stats_header)
        stats_section.add_widget(self.stats_grid)
        stats_section.height = dp(40) + stats_height + dp(10)
        
        # === ACTIONS SECTION ===
        actions_section = MDBoxLayout(
            orientation='vertical',
            size_hint_y=None,
            spacing=dp(10)
        )
        
        actions_title = MDLabel(
            text="Quick Actions",
            font_style="H5",
            bold=True,
            theme_text_color="Primary",
            size_hint_y=None,
            height=dp(40)
        )
        
        # Actions grid - responsive columns
        if width < 500:
            actions_cols = 1
        elif width < 800:
            actions_cols = 2
        else:
            actions_cols = 3
        
        actions_rows = (len(self.actions_data) + actions_cols - 1) // actions_cols
        actions_height = actions_rows * dp(100) + (actions_rows - 1) * dp(10)
        
        self.actions_grid = MDGridLayout(
            cols=actions_cols,
            size_hint_y=None,
            height=actions_height,
            spacing=dp(10)
        )
        
        for name, icon, screen, color in self.actions_data:
            btn = self.create_action_card(name, icon, screen, color)
            self.actions_grid.add_widget(btn)
        
        actions_section.add_widget(actions_title)
        actions_section.add_widget(self.actions_grid)
        actions_section.height = dp(40) + actions_height + dp(10)
        
        # === ACTIVITY SECTION ===
        activity_section = MDBoxLayout(
            orientation='vertical',
            size_hint_y=None,
            height=dp(370),
            spacing=dp(10),
            padding=[0, dp(15), 0, 0]  # Top padding for spacing
        )
        
        activity_title = MDLabel(
            text="Recent Activity",
            font_style="H5",
            bold=True,
            theme_text_color="Primary",
            size_hint_y=None,
            height=dp(40)
        )
        
        self.activity_list = MDBoxLayout(
            orientation='vertical',
            size_hint_y=None,
            spacing=dp(8)
        )
        self.activity_list.bind(minimum_height=self.activity_list.setter('height'))
        
        activity_section.add_widget(activity_title)
        activity_section.add_widget(self.activity_list)
        
        # Add all sections
        self.content_area.add_widget(stats_section)
        self.content_area.add_widget(actions_section)
        self.content_area.add_widget(activity_section)
    
    def create_stat_card(self, title, icon, color):
        """Create a stat card"""
        card = MDCard(
            size_hint=(1, None),
            height=dp(110),
            elevation=2,
            radius=[dp(12)],
            md_bg_color=color,
            padding=[dp(15), dp(15), dp(15), dp(15)]
        )
        
        content = MDBoxLayout(orientation='vertical', spacing=dp(5))
        
        top_row = MDBoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=dp(50)
        )
        
        icon_widget = MDIconButton(
            icon=icon,
            theme_text_color="Custom",
            text_color=(1, 1, 1, 1),
            disabled=True
        )
        
        value_label = MDLabel(
            text="0",
            font_style="H4",
            bold=True,
            theme_text_color="Custom",
            text_color=(1, 1, 1, 1),
            halign="right",
            size_hint_x=1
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
        
        # Store reference to value label
        card.value_label = value_label
        
        return card
    
    def create_action_card(self, name, icon, screen, color):
        """Create an action card"""
        card = MDCard(
            size_hint=(1, None),
            height=dp(100),
            elevation=2,
            radius=[dp(12)],
            md_bg_color=color,
            padding=[dp(15), dp(10), dp(15), dp(10)],
            on_release=lambda x, s=screen: self.navigate_to(s)
        )
        
        content = MDBoxLayout(
            orientation='vertical',
            spacing=dp(5)
        )
        
        icon_widget = MDIconButton(
            icon=icon,
            theme_text_color="Custom",
            text_color=(1, 1, 1, 1),
            disabled=True,
            pos_hint={'center_x': 0.5}
        )
        
        label = MDLabel(
            text=name,
            font_style="Body1",
            bold=True,
            theme_text_color="Custom",
            text_color=(1, 1, 1, 1),
            halign="center",
            size_hint_y=None,
            height=dp(30)
        )
        
        content.add_widget(icon_widget)
        content.add_widget(label)
        card.add_widget(content)
        
        return card
    
    def refresh_data(self):
        """Refresh dashboard data"""
        session = self.db.get_session()
        try:
            emp_count = session.query(Employee).filter_by(status='active').count()
            dept_count = session.query(Department).count()
            leave_count = session.query(Leave).filter_by(status='pending').count()
            payroll_count = session.query(Payroll).filter_by(status='pending').count()
            
            values = [str(emp_count), str(dept_count), str(leave_count), str(payroll_count)]
            
            for i, card in enumerate(self.stats_cards):
                if i < len(values) and hasattr(card, 'value_label'):
                    card.value_label.text = values[i]
            
            self.update_activity(session)
        finally:
            session.close()
    
    def update_activity(self, session):
        """Update recent activity"""
        if not hasattr(self, 'activity_list'):
            return
            
        self.activity_list.clear_widgets()
        
        recent_emps = session.query(Employee).order_by(Employee.created_at.desc()).limit(5).all()
        
        if not recent_emps:
            no_data = MDLabel(
                text="No recent activity",
                theme_text_color="Secondary",
                halign="center",
                size_hint_y=None,
                height=dp(50)
            )
            self.activity_list.add_widget(no_data)
        else:
            for emp in recent_emps:
                item = MDCard(
                    size_hint=(1, None),
                    height=dp(60),
                    elevation=1,
                    radius=[dp(8)],
                    md_bg_color=(0.98, 0.98, 0.99, 1),
                    padding=[dp(12), dp(8), dp(12), dp(8)]
                )
                
                row = MDBoxLayout(orientation='horizontal', spacing=dp(10))
                
                avatar = MDIconButton(
                    icon="account-circle",
                    theme_text_color="Primary",
                    disabled=True,
                    size_hint_x=None,
                    width=dp(40)
                )
                
                info = MDBoxLayout(orientation='vertical', size_hint_x=0.6)
                
                name = MDLabel(
                    text=f"{emp.first_name} {emp.last_name}",
                    font_style="Body1",
                    bold=True,
                    theme_text_color="Primary"
                )
                
                position = MDLabel(
                    text=emp.position or "Employee",
                    font_style="Caption",
                    theme_text_color="Secondary"
                )
                
                info.add_widget(name)
                info.add_widget(position)
                
                date_label = MDLabel(
                    text=emp.created_at.strftime('%b %d, %Y'),
                    font_style="Caption",
                    theme_text_color="Secondary",
                    halign="right",
                    size_hint_x=0.3
                )
                
                row.add_widget(avatar)
                row.add_widget(info)
                row.add_widget(date_label)
                
                item.add_widget(row)
                self.activity_list.add_widget(item)
    
    def navigate_to(self, screen_name):
        """Navigate to screen"""
        app = MDApp.get_running_app()
        app.root.current = screen_name
    
    def logout(self, instance):
        """Logout user"""
        app = MDApp.get_running_app()
        app.current_user = None
        app.root.current = 'login'
    
    def on_enter(self):
        """Called when screen is entered"""
        Clock.schedule_once(lambda dt: self.refresh_data(), 0.1)
