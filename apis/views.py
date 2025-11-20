from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.authentication import JWTAuthentication

from django.db.models import Q
from django.contrib.auth.hashers import check_password

from .models import Job, Profile
from .serializers import JobSerializer, ProfileSerializer, LoginSerializer


# ------------------------------------------------------
#   LOGIN → CREATE JWT USING PROFILE (NOT Django User)
# ------------------------------------------------------
class LoginView(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        username = serializer.validated_data["username"]
        password = serializer.validated_data["password"]

        try:
            profile = Profile.objects.get(username=username)
        except Profile.DoesNotExist:
            return Response({"error": "Invalid username"}, status=400)

        # Password check (plain or hashed)
        if not (check_password(password, profile.password) or password == profile.password):
            return Response({"error": "Wrong password"}, status=400)

        # Create Token PROPERLY
        refresh = RefreshToken.for_user(profile)

        # Add custom claims
        refresh["profile_id"] = str(profile.id)
        refresh["username"] = profile.username

        access = refresh.access_token

        return Response({
            "refresh": str(refresh),
            "access": str(access)
        })


# ------------------------------------------------------
#   GET PROFILE BASED ON JWT TOKEN
# ------------------------------------------------------
class UserProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # Get JWT token object
        auth = JWTAuthentication()
        raw_token = request.headers.get("Authorization").split()[1]
        validated_token = auth.get_validated_token(raw_token)

        profile_id = validated_token.get("profile_id")

        try:
            profile = Profile.objects.get(id=profile_id)
        except Profile.DoesNotExist:
            return Response({"error": "Profile not found"}, status=404)

        serializer = ProfileSerializer(profile)
        return Response(serializer.data)


# ------------------------------------------------------
#   CREATE JOB
# ------------------------------------------------------
class CreateJob(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = JobSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)


# ------------------------------------------------------
#   GET ALL JOBS
# ------------------------------------------------------
class GetAllJobs(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        jobs = Job.objects.all()
        serializer = JobSerializer(jobs, many=True)
        return Response(serializer.data)


# ------------------------------------------------------
#   GET JOB BY ID
# ------------------------------------------------------
class GetJobById(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, id):
        try:
            job = Job.objects.get(id=id)
        except Job.DoesNotExist:
            return Response({"error": "Job not found"}, status=404)

        serializer = JobSerializer(job)
        return Response(serializer.data)


# ------------------------------------------------------
#   GET JOB BY TITLE
# ------------------------------------------------------
class GetJobByTitle(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, title):
        jobs = Job.objects.filter(job_title__icontains=title)
        serializer = JobSerializer(jobs, many=True)
        return Response(serializer.data)


# ------------------------------------------------------
#   FILTER JOBS (job_type & salary)
# ------------------------------------------------------
class FilterJobs(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        job_type = request.GET.get("job_type")
        salary = request.GET.get("salary")

        queryset = Job.objects.all()

        if job_type:
            queryset = queryset.filter(job_type=job_type)

        if salary:
            queryset = queryset.filter(package__gte=salary)

        serializer = JobSerializer(queryset, many=True)
        return Response(serializer.data)


# ------------------------------------------------------
#   GET SIMILAR JOBS
# ------------------------------------------------------
class GetSimilarJobs(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, id):
        try:
            job = Job.objects.get(id=id)
        except Job.DoesNotExist:
            return Response({"error": "Job not found"}, status=404)

        similar = Job.objects.filter(
            Q(job_type=job.job_type) |
            Q(package__gte=job.package - 200000, package__lte=job.package + 200000)
        ).exclude(id=id)

        serializer = JobSerializer(similar, many=True)
        return Response(serializer.data)
