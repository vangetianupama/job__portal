# from django.conf import settings
# from .jwt_utils import decode_jwt

# def auth_user(request):
#     """Authenticate user using JWT from Authorization header."""
#     header = request.headers.get("Authorization")

#     if not header:
#         return None

#     try:
#         token = header.split(" ")[1]   # "Bearer <token>"
#         user_payload = decode_jwt(token)
#         return user_payload
#     except:
#         return None
