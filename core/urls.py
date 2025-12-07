from django.urls import path
from . import views

app_name = "core"

urlpatterns = [
    path("", views.home, name="home"),
    path("projects/", views.projects, name="projects"),
    path("projects/<slug:slug>/", views.project_detail, name="project_detail"),
    path("about/", views.about_view, name="about"),
    path("services/", views.services_view, name="services"),
    path("contact/", views.contact_view, name="contact"),
]
