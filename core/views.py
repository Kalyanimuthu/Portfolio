from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import (
    Hero,
    AboutSection,
    Skill,
    Service,
    Project,
    ContactMessage
)
from .forms import ContactForm


# ---------------------------------------------------------
# HOME PAGE
# ---------------------------------------------------------
def home(request):
    hero = Hero.objects.filter(show=True).first()
    about = AboutSection.objects.first()
    skills = Skill.objects.all()
    services = Service.objects.all()
    featured_projects = Project.objects.filter(featured=True)[:6]

    context = {
        "hero": hero,
        "about": about,
        "skills": skills,
        "services": services,
        "featured_projects": featured_projects,
    }
    return render(request, "core/home.html", context)


# ---------------------------------------------------------
# ALL PROJECTS
# ---------------------------------------------------------
def projects(request):
    project_list = Project.objects.all()

    return render(
        request,
        "core/projects.html",
        {"projects": project_list}
    )


# ---------------------------------------------------------
# PROJECT DETAIL PAGE
# ---------------------------------------------------------
def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug)
    tech_list = project.tech_stack.split(",")
    return render(request, "core/project_detail.html", {"project": project, "tech_list": tech_list})


# ---------------------------------------------------------
# ABOUT PAGE
# ---------------------------------------------------------
def about_view(request):
    about = AboutSection.objects.first()
    skills = Skill.objects.all()

    return render(
        request,
        "core/about.html",
        {"about": about, "skills": skills}
    )


# ---------------------------------------------------------
# SERVICES PAGE
# ---------------------------------------------------------
def services_view(request):
    services = Service.objects.all()

    return render(
        request,
        "core/services.html",
        {"services": services}
    )


# ---------------------------------------------------------
# CONTACT PAGE (With ContactForm)
# ---------------------------------------------------------
def contact_view(request):

    if request.method == "POST":
        form = ContactForm(request.POST)

        if form.is_valid():
            form.save()  # Saves ContactMessage model
            messages.success(request, "Your message has been sent. Thank you!")
            return redirect("core:contact")

    else:
        form = ContactForm()

    return render(
        request,
        "core/contact.html",
        {"form": form}
    )
