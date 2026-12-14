import re

def validate_reg_number(reg_number):
    """
    Validate registration number format
    This is a simple example - you can modify based on your requirements
    """
    if not reg_number:
        return False
    
    # A simple regex for alphanumeric registration numbers
    # Modify this based on your specific registration number format
    pattern = re.compile(r'^[A-Za-z0-9]+$')
    return bool(pattern.match(reg_number))
