from django.contrib.auth import get_user_model
from django.shortcuts import get_object_or_404
from .resolver import IdentifierResolver

User = get_user_model()

class AuthService:
    def authenticate_user(self, identifier, password):
        try:
            # 1. Strategy Resolution logic
            field_name = IdentifierResolver.resolve(identifier)
            
            # 2. Database validation logic (handling your specific NULL scenario)
            query_kwargs = {field_name: identifier}
            user = User.objects.filter(**query_kwargs).exclude(**{f"{field_name}__isnull": True}).first()
            
            # 3. Credential validation logic
            if user and user.check_password(password):
                return user
                
        except ValueError:
            return None
            
        return None