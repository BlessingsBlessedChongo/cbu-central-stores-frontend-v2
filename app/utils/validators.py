import re
from datetime import datetime
from flask import current_app

class Validators:
    @staticmethod
    def validate_email(email):
        """Validate email format"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @staticmethod
    def validate_username(username):
        """Validate username format"""
        if len(username) < 3 or len(username) > 30:
            return False
        pattern = r'^[a-zA-Z0-9_]+$'
        return re.match(pattern, username) is not None
    
    @staticmethod
    def validate_password(password):
        """Validate password strength"""
        if len(password) < 8:
            return False, "Password must be at least 8 characters long"
        
        if not re.search(r'[A-Z]', password):
            return False, "Password must contain at least one uppercase letter"
        
        if not re.search(r'[a-z]', password):
            return False, "Password must contain at least one lowercase letter"
        
        if not re.search(r'[0-9]', password):
            return False, "Password must contain at least one number"
        
        return True, "Password is valid"
    
    @staticmethod
    def validate_quantity(quantity):
        """Validate quantity (must be positive integer)"""
        try:
            qty = int(quantity)
            return qty > 0
        except (ValueError, TypeError):
            return False
    
    @staticmethod
    def validate_priority(priority):
        """Validate priority value"""
        valid_priorities = ['LOW', 'MEDIUM', 'HIGH', 'URGENT']
        return priority.upper() in valid_priorities
    
    @staticmethod
    def validate_date(date_string, format='%Y-%m-%d'):
        """Validate date format"""
        try:
            datetime.strptime(date_string, format)
            return True
        except ValueError:
            return False
    
    @staticmethod
    def validate_department(department):
        """Validate department code"""
        valid_departments = [
            'COMPUTER_SCIENCE', 'ELECTRICAL_ENGINEERING', 'MECHANICAL_ENGINEERING',
            'CIVIL_ENGINEERING', 'BUSINESS_STUDIES', 'MATHEMATICS', 'PHYSICS',
            'CHEMISTRY', 'BIOLOGY', 'ENGLISH', 'HISTORY'
        ]
        return department in valid_departments
    
    @staticmethod
    def validate_role(role):
        """Validate user role"""
        valid_roles = ['admin', 'stores_manager', 'procurement', 'cfo', 'department_dean']
        return role in valid_roles

# Create validator instance
validators = Validators()