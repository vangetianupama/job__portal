# from rest_framework import serializers
# from .models import Job, Profile
# from django.contrib.auth import authenticate
# from rest_framework_simplejwt.tokens import RefreshToken

# class LoginSerializer(serializers.Serializer):
#     username = serializers.CharField()
#     password = serializers.CharField()

#     def validate(self, data):
#         user = authenticate(username=data["username"], password=data["password"])
#         if not user:
#             raise serializers.ValidationError("Invalid username or password")

#         refresh = RefreshToken.for_user(user)

#         return {
#             "access": str(refresh.access_token),
#             "refresh": str(refresh),
#         }


# class ProfileSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Profile
#         fields = '__all__'


# class JobSerializer(serializers.ModelSerializer):
#     package = serializers.SerializerMethodField()

#     class Meta:
#         model = Job
#         fields = '__all__'

#     def get_package(self, obj):
        # return f"{obj.package} LPA"
from rest_framework import serializers
from .models import Job, Profile
from django.contrib.auth.hashers import check_password

class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ["id", "username", "profile_image_url", "short_bio"]


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()


class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model = Job
        fields = "__all__"
class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ["username", "profile_image_url", "short_bio"]

