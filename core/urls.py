
from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("password-check/", views.password_check, name="password_check"),
    path("hash-tool/", views.hash_tool, name="hash_tool"),
    path("header-analyzer/", views.header_analyzer, name="header_analyzer"),
    path("log-analyzer/", views.log_analyzer, name="log_analyzer"),
    path("ai-assistant/", views.ai_assistant, name="ai_assistant"),
    path("reports/", views.reports, name="reports"),
    path("activity-history/", views.activity_history, name="activity_history"),
]
