from django.urls import path
from .views import *
from jobs import views

urlpatterns = [
    path('create/', create_job),
    path('', get_jobs),
    path('<int:job_id>/', get_job),
    path('<int:job_id>/update/', update_job),
    path('<int:job_id>/delete/', delete_job),
    path('<int:job_id>/duplicate/', duplicate_job),
    path(
'analytics/',views.analytics),
]