"""
Department Management Screen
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
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from database import DatabaseManager
from models import Department


class DepartmentScreen(MDScreen):
    """Department management screen"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'departments'
        self.db = DatabaseManager()
        self.dialog = None
        self.current_dept = None
        self.build_ui()
    
    def build_ui(self):
        """Build department management UI"""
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
            text="Department Management",
            theme_text_color="Primary",
            font_style="H4",
            bold=True
        )
        
        add_btn = MDRaisedButton(
            text="Add Department",
            size_hint_x=None,
            width=dp(180),
            on_release=self.show_add_dialog
        )
        
        header.add_widget(back_btn)
        header.add_widget(title)
        header.add_widget(BoxLayout())  # Spacer
        header.add_widget(add_btn)
        
        # Department list
        scroll = MDScrollView()
        self.dept_list = MDBoxLayout(
            orientation='vertical',
            spacing=dp(10),
            size_hint_y=None,
            adaptive_height=True
        )
        scroll.add_widget(self.dept_list)
        
        main_layout.add_widget(header)
        main_layout.add_widget(scroll)
        
        self.add_widget(main_layout)
        
        self.load_departments()
    
    def load_departments(self):
        """Load departments from database"""
        self.dept_list.clear_widgets()
        session = self.db.get_session()
        try:
            departments = session.query(Department).all()
            
            if not departments:
                card = MDCard(
                    padding=dp(20),
                    size_hint_y=None,
                    height=dp(80)
                )
                label = MDLabel(
                    text="No departments found",
                    halign="center"
                )
                card.add_widget(label)
                self.dept_list.add_widget(card)
            else:
                for dept in departments:
                    card = self.create_department_card(dept)
                    self.dept_list.add_widget(card)
        finally:
            session.close()
    
    def create_department_card(self, department):
        """Create department card"""
        card = MDCard(
            padding=dp(20),
            spacing=dp(10),
            size_hint_y=None,
            height=dp(120),
            elevation=3,
            radius=[10, 10, 10, 10]
        )
        
        layout = MDBoxLayout(
            orientation='horizontal',
            spacing=dp(15)
        )
        
        # Department info
        info_layout = MDBoxLayout(
            orientation='vertical',
            spacing=dp(5),
            size_hint_x=0.7
        )
        
        name_label = MDLabel(
            text=department.name,
            theme_text_color="Primary",
            font_style="H5",
            bold=True
        )
        
        desc_label = MDLabel(
            text=department.description or "No description",
            theme_text_color="Secondary",
            font_style="Body2"
        )
        
        emp_count = len(department.employees) if department.employees else 0
        count_label = MDLabel(
            text=f"Employees: {emp_count}",
            theme_text_color="Secondary",
            font_style="Caption"
        )
        
        info_layout.add_widget(name_label)
        info_layout.add_widget(desc_label)
        info_layout.add_widget(count_label)
        
        # Action buttons
        action_layout = MDBoxLayout(
            orientation='horizontal',
            spacing=dp(5),
            size_hint_x=0.3
        )
        
        edit_btn = MDIconButton(
            icon="pencil",
            theme_text_color="Primary",
            on_release=lambda x, d=department: self.show_edit_dialog(d)
        )
        
        delete_btn = MDIconButton(
            icon="delete",
            theme_text_color="Error",
            on_release=lambda x, d=department: self.delete_department(d)
        )
        
        action_layout.add_widget(edit_btn)
        action_layout.add_widget(delete_btn)
        action_layout.add_widget(BoxLayout())
        
        layout.add_widget(info_layout)
        layout.add_widget(action_layout)
        
        card.add_widget(layout)
        return card
    
    def show_add_dialog(self, instance):
        """Show add department dialog"""
        self.current_dept = None
        self.show_department_dialog()
    
    def show_edit_dialog(self, department):
        """Show edit department dialog"""
        self.current_dept = department
        self.show_department_dialog()
    
    def show_department_dialog(self):
        """Show department form dialog"""
        content = MDBoxLayout(
            orientation='vertical',
            spacing=dp(15),
            size_hint_y=None,
            height=dp(300)
        )
        
        self.name_field = MDTextField(
            hint_text="Department Name",
            mode="fill",
            size_hint_y=None,
            height=dp(60)
        )
        
        self.desc_field = MDTextField(
            hint_text="Description",
            mode="fill",
            size_hint_y=None,
            height=dp(100),
            multiline=True
        )
        
        if self.current_dept:
            self.name_field.text = self.current_dept.name
            self.desc_field.text = self.current_dept.description or ""
        
        content.add_widget(self.name_field)
        content.add_widget(self.desc_field)
        
        self.dialog = MDDialog(
            title="Add Department" if not self.current_dept else "Edit Department",
            type="custom",
            content_cls=content,
            buttons=[
                MDFlatButton(
                    text="CANCEL",
                    on_release=self.close_dialog
                ),
                MDRaisedButton(
                    text="SAVE",
                    on_release=self.save_department
                )
            ]
        )
        self.dialog.open()
    
    def save_department(self, instance):
        """Save department"""
        session = self.db.get_session()
        try:
            if self.current_dept:
                self.current_dept.name = self.name_field.text
                self.current_dept.description = self.desc_field.text
            else:
                dept = Department(
                    name=self.name_field.text,
                    description=self.desc_field.text
                )
                session.add(dept)
            
            session.commit()
            self.close_dialog(None)
            self.load_departments()
        except Exception as e:
            session.rollback()
            print(f"Error saving department: {e}")
        finally:
            session.close()
    
    def delete_department(self, department):
        """Delete department"""
        session = self.db.get_session()
        try:
            session.delete(department)
            session.commit()
            self.load_departments()
        except Exception as e:
            session.rollback()
            print(f"Error deleting department: {e}")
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
        self.load_departments()
