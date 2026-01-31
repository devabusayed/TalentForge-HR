"""
Register Screen
"""
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.textfield import MDTextField
from kivymd.uix.label import MDLabel
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.card import MDCard
from kivy.uix.boxlayout import BoxLayout
from kivy.metrics import dp
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from auth import AuthManager


class RegisterScreen(MDScreen):
    """Registration screen"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'register'
        self.auth_manager = AuthManager()
        self.build_ui()
    
    def build_ui(self):
        """Build the register UI"""
        main_layout = MDBoxLayout(
            orientation='vertical',
            spacing=dp(20),
            padding=dp(40),
            md_bg_color=(0.95, 0.95, 0.97, 1)
        )
        
        # Title
        title = MDLabel(
            text="Create Account",
            theme_text_color="Primary",
            font_style="H3",
            halign="center",
            bold=True,
            size_hint_y=None,
            height=dp(80)
        )
        
        # Register card - Responsive
        from kivy.core.window import Window
        card_width = min(dp(400), Window.width * 0.9)
        card_height = dp(550)
        
        register_card = MDCard(
            orientation='vertical',
            padding=dp(30),
            spacing=dp(20),
            size_hint=(None, None),
            size=(card_width, card_height),
            pos_hint={'center_x': 0.5, 'center_y': 0.5},
            elevation=8,
            radius=[15, 15, 15, 15]
        )
        
        form_layout = MDBoxLayout(
            orientation='vertical',
            spacing=dp(15)
        )
        
        self.username_field = MDTextField(
            hint_text="Username",
            mode="fill",
            size_hint_y=None,
            height=dp(55),
            icon_left="account"
        )
        
        self.email_field = MDTextField(
            hint_text="Email",
            mode="fill",
            size_hint_y=None,
            height=dp(55),
            icon_left="email"
        )
        
        self.password_field = MDTextField(
            hint_text="Password",
            mode="fill",
            size_hint_y=None,
            height=dp(55),
            icon_left="lock",
            password=True
        )
        
        self.confirm_password_field = MDTextField(
            hint_text="Confirm Password",
            mode="fill",
            size_hint_y=None,
            height=dp(55),
            icon_left="lock",
            password=True
        )
        
        self.error_label = MDLabel(
            text="",
            theme_text_color="Error",
            halign="center",
            size_hint_y=None,
            height=dp(30)
        )
        
        register_button = MDRaisedButton(
            text="Register",
            size_hint_y=None,
            height=dp(50),
            md_bg_color=(0.3, 0.7, 0.5, 1),
            on_release=self.register
        )
        
        back_button = MDRaisedButton(
            text="Back to Login",
            size_hint_y=None,
            height=dp(50),
            md_bg_color=(0.6, 0.6, 0.6, 1),
            on_release=self.back_to_login
        )
        
        form_layout.add_widget(self.username_field)
        form_layout.add_widget(self.email_field)
        form_layout.add_widget(self.password_field)
        form_layout.add_widget(self.confirm_password_field)
        form_layout.add_widget(self.error_label)
        form_layout.add_widget(register_button)
        form_layout.add_widget(back_button)
        
        register_card.add_widget(form_layout)
        
        main_layout.add_widget(BoxLayout(size_hint_y=0.15))
        main_layout.add_widget(title)
        main_layout.add_widget(register_card)
        main_layout.add_widget(BoxLayout())
        
        self.add_widget(main_layout)
    
    def register(self, instance):
        """Handle registration"""
        username = self.username_field.text.strip()
        email = self.email_field.text.strip()
        password = self.password_field.text
        confirm_password = self.confirm_password_field.text
        
        if not all([username, email, password, confirm_password]):
            self.error_label.text = "Please fill all fields"
            return
        
        if password != confirm_password:
            self.error_label.text = "Passwords do not match"
            return
        
        if len(password) < 6:
            self.error_label.text = "Password must be at least 6 characters"
            return
        
        result = self.auth_manager.register(username, email, password)
        
        if result['success']:
            self.error_label.text = "Registration successful! Please login."
            # Auto switch to login after 1 second
            from kivy.clock import Clock
            Clock.schedule_once(lambda dt: self.back_to_login(None), 1)
        else:
            self.error_label.text = result.get('message', 'Registration failed')
    
    def back_to_login(self, instance):
        """Go back to login screen"""
        app = MDApp.get_running_app()
        app.root.current = 'login'
