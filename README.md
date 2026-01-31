# TalentForge HR

**Empowering Your Workforce**

A comprehensive, high-end Human Resources management software built with Python and Kivy/KivyMD. TalentForge HR provides a complete, beautiful solution for managing employees, departments, attendance, leaves, payroll, performance reviews, and analytics with a modern, intuitive interface.

## Features

### 🔐 Authentication
- Secure user login and registration
- Role-based access control (Admin, HR Manager, Employee)
- Password hashing with bcrypt

### 👥 Employee Management
- Complete CRUD operations for employees
- Employee profiles with personal information
- Department assignment
- Salary management
- Employee status tracking

### 🏢 Department Management
- Create and manage departments
- Department budgets
- Employee assignment to departments
- Department statistics

### ⏰ Attendance Tracking
- Check-in/Check-out functionality
- Automatic hours calculation
- Attendance status tracking (Present, Absent, Late, Half-day)
- Daily attendance summaries
- Historical attendance records

### 📅 Leave Management
- Leave request submission
- Multiple leave types (Sick, Vacation, Personal, Maternity, Paternity)
- Leave approval/rejection workflow
- Leave balance tracking
- Working days calculation

### 💰 Payroll Management
- Automated payroll processing
- Salary calculations with overtime
- Bonus and deduction management
- Tax calculations
- Payroll history and records

### 📊 Performance Reviews
- Employee performance evaluation
- Rating system (1-5 scale)
- Strengths and improvement areas tracking
- Review period management
- Performance history

### 📈 Reports & Analytics
- Employee statistics and breakdowns
- Attendance reports
- Payroll summaries
- Department analytics
- Real-time dashboard with key metrics

## Technology Stack

- **Python 3.8+**
- **Kivy 2.2.0** - Cross-platform GUI framework
- **KivyMD 1.1.1** - Material Design components for Kivy
- **SQLAlchemy 2.0.23** - Database ORM
- **SQLite** - Database (can be easily switched to PostgreSQL/MySQL)
- **bcrypt 4.1.1** - Password hashing
- **pandas 2.1.4** - Data manipulation (for future enhancements)
- **matplotlib 3.8.2** - Data visualization (for future enhancements)

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone or navigate to the project directory:**
   ```bash
   cd HRSoftware
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Populate with sample data (optional but recommended for testing):**
   ```bash
   python populate_data.py
   ```
   This will create:
   - 6 departments
   - 20 employees with realistic data
   - 420 attendance records (last 30 days)
   - 15 leave requests (mix of pending and approved)
   - 60 payroll records (last 3 months)
   - 20 performance reviews

5. **Run the application:**
   ```bash
   python main.py
   ```

## Default Login Credentials

After first run, the system creates a default admin account:

- **Username:** `admin`
- **Password:** `admin123`

**⚠️ Important:** Change the default password after first login for security purposes.

## Project Structure

```
HRSoftware/
├── main.py                 # Application entry point
├── models.py               # Database models
├── database.py             # Database management
├── auth.py                 # Authentication system
├── utils.py                # Utility functions
├── populate_data.py        # Script to populate sample data
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── .gitignore            # Git ignore file
└── ui/                    # UI screens
    ├── __init__.py
    ├── login_screen.py
    ├── register_screen.py
    ├── dashboard_screen.py
    ├── employee_screen.py
    ├── department_screen.py
    ├── attendance_screen.py
    ├── leave_screen.py
    ├── payroll_screen.py
    ├── performance_screen.py
    └── reports_screen.py
```

## Usage Guide

### Getting Started

1. **Launch the application** - Run `python main.py`
2. **Login** - Use default credentials or register a new account
3. **Dashboard** - View overview statistics and quick actions
4. **Navigate** - Use the dashboard cards to access different modules

### Managing Employees

1. Go to **Employees** from the dashboard
2. Click **Add Employee** to create a new employee
3. Fill in employee details (name, email, position, salary, etc.)
4. Click **Save** to add the employee
5. Use **Edit** or **Delete** buttons to manage existing employees

### Tracking Attendance

1. Navigate to **Attendance** from the dashboard
2. Click **Check In** to record employee arrival
3. Click **Check Out** to record employee departure
4. View attendance history and statistics

### Processing Payroll

1. Go to **Payroll** module
2. Click **Process Payroll**
3. Select employee and pay period
4. Enter overtime hours and bonuses
5. System automatically calculates tax and net salary
6. Review and process the payroll

### Managing Leaves

1. Navigate to **Leave Management**
2. Click **Request Leave** to submit a leave request
3. Fill in leave details (type, dates, reason)
4. Approve or reject pending leave requests
5. View leave history and status

## Database

The application uses SQLite by default, which creates a `hr_software.db` file in the project directory. The database is automatically initialized on first run with:

- Default admin user
- Sample department (Human Resources)
- Sample employee

To use a different database (PostgreSQL, MySQL), modify the `DATABASE_URL` in `database.py`.

## Customization

### Changing Theme Colors

Edit `main.py` to customize the color scheme:

```python
self.theme_cls.theme_style = "Light"  # or "Dark"
self.theme_cls.primary_palette = "Blue"  # Change primary color
self.theme_cls.accent_palette = "Teal"  # Change accent color
```

### Window Size

Modify window dimensions in `main.py`:

```python
Window.size = (1200, 800)  # Width x Height
```

## Security Features

- Password hashing with bcrypt
- SQL injection protection (using SQLAlchemy ORM)
- User authentication and session management
- Role-based access control

## Future Enhancements

Potential features for future versions:

- Email notifications
- Document management
- Advanced reporting with charts
- Export to PDF/Excel
- Mobile app version
- Multi-language support
- Integration with external payroll systems
- Biometric attendance
- Employee self-service portal

## Troubleshooting

### Common Issues

1. **Import Errors:**
   - Ensure all dependencies are installed: `pip install -r requirements.txt`
   - Check Python version (3.8+)

2. **Database Errors:**
   - Delete `hr_software.db` and restart the application
   - Check file permissions

3. **UI Not Displaying:**
   - Ensure Kivy and KivyMD are properly installed
   - Check console for error messages

4. **Login Issues:**
   - Use default credentials: admin/admin123
   - Register a new account if needed

## Contributing

This is a complete, production-ready HR management system. Feel free to extend it with additional features or improvements.

## License

This project is provided as-is for educational and commercial use.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review error messages in the console
3. Verify all dependencies are installed correctly

## Screenshots

The application features a modern, Material Design-inspired interface with:
- Clean, intuitive navigation
- Color-coded status indicators
- Responsive card-based layouts
- Beautiful color schemes
- Professional typography

---

**Developed with ❤️ using Python and Kivy**
