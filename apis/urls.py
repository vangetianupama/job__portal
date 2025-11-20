from django.urls import path
from apis.views import (
    LoginView,
    CreateJob,
    GetAllJobs,
    GetJobById,
    GetJobByTitle,
    FilterJobs,
    GetSimilarJobs,
    UserProfileView,
)

urlpatterns = [
    path("login/", LoginView.as_view()),

    path("jobs/", GetAllJobs.as_view()),
    path("jobs/create/", CreateJob.as_view()),
    path("jobs/<uuid:id>/", GetJobById.as_view()),
    path("jobs/title/<str:title>/", GetJobByTitle.as_view()),
    path("jobs/filter/", FilterJobs.as_view()),
    path("jobs/similar/<uuid:id>/", GetSimilarJobs.as_view()),
    path("profile/", UserProfileView.as_view()),

]
