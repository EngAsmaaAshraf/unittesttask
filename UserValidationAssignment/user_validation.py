import re

class UserValidation:
    @staticmethod
    def validate_email(email):
        if not email or not isinstance(email, str):
            return False
        email = email.strip()
        pattern = r'^[\w\.-]+@[\w\.-]+\.[a-zA-Z]{2,}$'
        if re.match(pattern, email):
            return True
        return False

    @staticmethod
    def validate_username(username):
        if not username or not isinstance(username, str):
            return False
        username = username.strip()
        if len(username) < 3 or len(username) > 20:
            return False
        if re.match(r'^[A-Za-z0-9_]+$', username):
            return True
        return False

    @staticmethod
    def validate_phone_number(phone):
        if not phone or not isinstance(phone, str):
            return False
        phone = phone.strip()
        if not phone.isdigit():
            return False
        if re.match(r'^(010|011|012|015)\d{8}$', phone):
            return True
        if re.match(r'^(20)(10|11|12|15)\d{8}$', phone):
            return True
        return False

    @staticmethod
    def validate_national_id(national_id):
        if not national_id or not isinstance(national_id, str):
            return False
        national_id = national_id.strip()
        if not national_id.isdigit() or len(national_id) != 14:
            return False
        if national_id[0] not in ['2', '3']:
            return False
        year = int(national_id[1:3])
        month = int(national_id[3:5])
        day = int(national_id[5:7])
        gov = int(national_id[7:9])
        if month < 1 or month > 12:
            return False
        if day < 1 or day > 31:
            return False
        if gov < 1 or gov > 88:
            return False
        return True
