from django.urls import path
from . import views

urlpatterns = [
    path('questions/', views.get_questions),
    path('questions/', views.create_question),
    path('questions/<int:question_id>/', views.get_question_detail),
    path('questions/<int:question_id>/', views.delete_question),
    path('questions/<int:question_id>/answers/', views.create_answer),
    path('answers/<int:answer_id>/', views.get_answer_detail),
    path('answers/<int:answer_id>/', views.delete_answer),
]