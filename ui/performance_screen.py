"""
Performance Review Screen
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
from models import PerformanceReview, Employee
from utils import format_date


class PerformanceScreen(MDScreen):
    """Performance review screen"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'performance'
        self.db = DatabaseManager()
        self.dialog = None
        self.build_ui()
    
    def build_ui(self):
        """Build performance review UI"""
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
            text="Performance Reviews",
            theme_text_color="Primary",
            font_style="H4",
            bold=True
        )
        
        add_btn = MDRaisedButton(
            text="New Review",
            size_hint_x=None,
            width=dp(140),
            on_release=self.show_review_dialog
        )
        
        header.add_widget(back_btn)
        header.add_widget(title)
        header.add_widget(BoxLayout())
        header.add_widget(add_btn)
        
        # Reviews list
        scroll = MDScrollView()
        self.review_list = MDBoxLayout(
            orientation='vertical',
            spacing=dp(10),
            size_hint_y=None,
            adaptive_height=True
        )
        scroll.add_widget(self.review_list)
        
        main_layout.add_widget(header)
        main_layout.add_widget(scroll)
        
        self.add_widget(main_layout)
        
        self.load_reviews()
    
    def load_reviews(self):
        """Load performance reviews"""
        self.review_list.clear_widgets()
        session = self.db.get_session()
        try:
            reviews = session.query(PerformanceReview).order_by(PerformanceReview.created_at.desc()).all()
            
            if not reviews:
                card = MDCard(
                    padding=dp(20),
                    size_hint_y=None,
                    height=dp(80)
                )
                label = MDLabel(
                    text="No performance reviews found",
                    halign="center"
                )
                card.add_widget(label)
                self.review_list.add_widget(card)
            else:
                for review in reviews:
                    card = self.create_review_card(review)
                    self.review_list.add_widget(card)
        finally:
            session.close()
    
    def create_review_card(self, review):
        """Create review card"""
        # Color based on rating
        if review.rating >= 4:
            color = (0.2, 0.7, 0.3, 1)
        elif review.rating >= 3:
            color = (0.9, 0.6, 0.2, 1)
        else:
            color = (0.9, 0.3, 0.3, 1)
        
        card = MDCard(
            padding=dp(20),
            size_hint_y=None,
            height=dp(200),
            elevation=3,
            radius=[10, 10, 10, 10],
            md_bg_color=color
        )
        
        layout = MDBoxLayout(
            orientation='vertical',
            spacing=dp(10)
        )
        
        emp_name = f"{review.employee.first_name} {review.employee.last_name}"
        name_label = MDLabel(
            text=emp_name,
            theme_text_color="Custom",
            text_color=(1, 1, 1, 1),
            font_style="H5",
            bold=True
        )
        
        period = f"{format_date(review.review_period_start)} to {format_date(review.review_period_end)}"
        period_label = MDLabel(
            text=period,
            theme_text_color="Custom",
            text_color=(1, 1, 1, 0.9),
            font_style="Body2"
        )
        
        rating_label = MDLabel(
            text=f"Rating: {review.rating}/5",
            theme_text_color="Custom",
            text_color=(1, 1, 1, 1),
            font_style="H6",
            bold=True
        )
        
        if review.strengths:
            strengths_label = MDLabel(
                text=f"Strengths: {review.strengths[:100]}...",
                theme_text_color="Custom",
                text_color=(1, 1, 1, 0.9),
                font_style="Caption"
            )
            layout.add_widget(strengths_label)
        
        layout.add_widget(name_label)
        layout.add_widget(period_label)
        layout.add_widget(rating_label)
        
        card.add_widget(layout)
        return card
    
    def show_review_dialog(self, instance):
        """Show new review dialog"""
        session = self.db.get_session()
        try:
            employees = session.query(Employee).filter_by(status='active').all()
            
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
            
            self.employee_field = MDTextField(
                hint_text="Employee (using first employee)",
                mode="fill",
                size_hint_y=None,
                height=dp(60),
                disabled=True
            )
            
            self.period_start_field = MDTextField(
                hint_text="Review Period Start (YYYY-MM-DD)",
                mode="fill",
                size_hint_y=None,
                height=dp(60)
            )
            
            self.period_end_field = MDTextField(
                hint_text="Review Period End (YYYY-MM-DD)",
                mode="fill",
                size_hint_y=None,
                height=dp(60)
            )
            
            self.rating_field = MDTextField(
                hint_text="Rating (1-5)",
                mode="fill",
                size_hint_y=None,
                height=dp(60)
            )
            
            self.strengths_field = MDTextField(
                hint_text="Strengths",
                mode="fill",
                size_hint_y=None,
                height=dp(100),
                multiline=True
            )
            
            self.improvements_field = MDTextField(
                hint_text="Areas for Improvement",
                mode="fill",
                size_hint_y=None,
                height=dp(100),
                multiline=True
            )
            
            self.comments_field = MDTextField(
                hint_text="Comments",
                mode="fill",
                size_hint_y=None,
                height=dp(100),
                multiline=True
            )
            
            if employees:
                self.employee_field.text = f"{employees[0].first_name} {employees[0].last_name}"
            
            form.add_widget(self.employee_field)
            form.add_widget(self.period_start_field)
            form.add_widget(self.period_end_field)
            form.add_widget(self.rating_field)
            form.add_widget(self.strengths_field)
            form.add_widget(self.improvements_field)
            form.add_widget(self.comments_field)
            
            scroll.add_widget(form)
            content.add_widget(scroll)
            
            self.dialog = MDDialog(
                title="New Performance Review",
                type="custom",
                content_cls=content,
                buttons=[
                    MDFlatButton(
                        text="CANCEL",
                        on_release=self.close_dialog
                    ),
                    MDRaisedButton(
                        text="SAVE",
                        on_release=lambda x: self.save_review(employees[0] if employees else None)
                    )
                ],
                size_hint=(0.9, 0.9)
            )
            self.dialog.open()
        finally:
            session.close()
    
    def save_review(self, employee):
        """Save performance review"""
        if not employee:
            return
        
        session = self.db.get_session()
        try:
            period_start = datetime.strptime(self.period_start_field.text, "%Y-%m-%d").date()
            period_end = datetime.strptime(self.period_end_field.text, "%Y-%m-%d").date()
            rating = int(self.rating_field.text)
            
            # Get reviewer (using first employee as reviewer for demo)
            reviewer = session.query(Employee).first()
            
            review = PerformanceReview(
                employee_id=employee.id,
                review_period_start=period_start,
                review_period_end=period_end,
                reviewer_id=reviewer.id if reviewer else employee.id,
                rating=rating,
                strengths=self.strengths_field.text,
                areas_for_improvement=self.improvements_field.text,
                comments=self.comments_field.text,
                status='completed'
            )
            
            session.add(review)
            session.commit()
            self.close_dialog(None)
            self.load_reviews()
        except Exception as e:
            session.rollback()
            print(f"Error saving review: {e}")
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
        self.load_reviews()
