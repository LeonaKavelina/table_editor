class User:
    def __init__(self, username, password, role, full_name="", user_id=None):
        self.id = user_id
        self.username = username
        self.password = password
        self.role = role
        self.full_name = full_name
    
    def has_permission(self, permission):
        from models.constants import PERMISSIONS
        return PERMISSIONS.get(self.role, {}).get(permission, False)