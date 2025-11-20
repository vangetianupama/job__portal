# import jwt
# from datetime import datetime, timedelta
# from django.conf import settings

# def create_jwt(username):
#     payload = {
#         "username": username,
#         "iat": datetime.utcnow(),
#         "exp": datetime.utcnow() + timedelta(days=1),
#     }
#     return jwt.encode(payload, settings.SECRET_KEY, algorithm="HS256")


# def decode_jwt(token):
#     try:
#         return jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
#     except:
#         return None
