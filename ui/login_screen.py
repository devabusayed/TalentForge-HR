"""
Login Screen - Beautiful authentication interface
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

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from auth import AuthManager


class LoginScreen(MDScreen):
    """Beautiful login screen"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'login'
        self.auth_manager = AuthManager()
        self.build_ui()
    
    def build_ui(self):
        """Build the login UI"""
        # Main container
        main_layout = MDBoxLayout(
            orientation='vertical',
            spacing=dp(20),
            padding=dp(40),
            md_bg_color=(0.95, 0.95, 0.97, 1)
        )
        
        # Logo/Title section
        title_box = MDBoxLayout(
            orientation='vertical',
            spacing=dp(10),
            size_hint_y=None,
            height=dp(150)
        )
        
        title = MDLabel(
            text="TalentForge HR",
            theme_text_color="Primary",
            font_style="H3",
            halign="center",
            bold=True
        )
        
        subtitle = MDLabel(
            text="Empowering Your Workforce",
            theme_text_color="Secondary",
            font_style="Body1",
            halign="center"
        )
        
        title_box.add_widget(title)
        title_box.add_widget(subtitle)
        
        # Login card - Responsive
        from kivy.core.window import Window
        card_width = min(dp(400), Window.width * 0.9)
        card_height = dp(450)
        
        login_card = MDCard(
            orientation='vertical',
            padding=dp(30),
            spacing=dp(20),
            size_hint=(None, None),
            size=(card_width, card_height),
            pos_hint={'center_x': 0.5, 'center_y': 0.5},
            elevation=8,
            radius=[15, 15, 15, 15]
        )
        
        # Form fields
        form_layout = MDBoxLayout(
            orientation='vertical',
            spacing=dp(20)
        )
        
        self.username_field = MDTextField(
            hint_text="Username",
            mode="fill",
            size_hint_y=None,
            height=dp(60),
            icon_left="account",
            required=True
        )
        
        self.password_field = MDTextField(
            hint_text="Password",
            mode="fill",
            size_hint_y=None,
            height=dp(60),
            icon_left="lock",
            password=True,
            required=True
        )
        
        self.error_label = MDLabel(
            text="",
            theme_text_color="Error",
            halign="center",
            size_hint_y=None,
            height=dp(30)
        )
        
        # Login button
        login_button = MDRaisedButton(
            text="Login",
            size_hint_y=None,
            height=dp(50),
            md_bg_color=(0.2, 0.6, 0.9, 1),
            on_release=self.login
        )
        
        # Register button
        register_button = MDRaisedButton(
            text="Register",
            size_hint_y=None,
            height=dp(50),
            md_bg_color=(0.3, 0.7, 0.5, 1),
            on_release=self.show_register
        )
        
        form_layout.add_widget(self.username_field)
        form_layout.add_widget(self.password_field)
        form_layout.add_widget(self.error_label)
        form_layout.add_widget(login_button)
        form_layout.add_widget(register_button)
        
        login_card.add_widget(form_layout)
        
        # Add to main layout
        main_layout.add_widget(BoxLayout(size_hint_y=0.2))
        main_layout.add_widget(title_box)
        main_layout.add_widget(login_card)
        main_layout.add_widget(BoxLayout())
        
        self.add_widget(main_layout)
    
    def login(self, instance):
        """Handle login"""
        username = self.username_field.text.strip()
        password = self.password_field.text
        
        if not username or not password:
            self.error_label.text = "Please enter username and password"
            return
        
        result = self.auth_manager.login(username, password)
        
        if result['success']:
            self.error_label.text = ""
            # Switch to dashboard
            app = MDApp.get_running_app()
            app.current_user = result['user']
            app.root.current = 'dashboard'
        else:
            self.error_label.text = result.get('message', 'Login failed')
    
    def show_register(self, instance):
        """Show register screen"""
        app = MDApp.get_running_app()
        app.root.current = 'register'
