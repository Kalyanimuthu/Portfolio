from django.contrib import admin
from .models import (
    Hero,
    AboutSection,
    Skill,
    Service,
    Project,
    ContactMessage
)

# ---------------------------------------------------------
# HERO ADMIN
# ---------------------------------------------------------
@admin.register(Hero)
class HeroAdmin(admin.ModelAdmin):
    list_display = ("name", "tagline", "show")
    list_editable = ("show",)
    search_fields = ("name", "tagline")


# ---------------------------------------------------------
# ABOUT ADMIN
# ---------------------------------------------------------
@admin.register(AboutSection)
class AboutSectionAdmin(admin.ModelAdmin):
    list_display = ("title",)
    search_fields = ("title",)


# ---------------------------------------------------------
# SKILL ADMIN
# ---------------------------------------------------------
@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "level")
    list_editable = ("level",)
    search_fields = ("name",)


# ---------------------------------------------------------
# SERVICE ADMIN
# ---------------------------------------------------------
@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("title",)
    search_fields = ("title",)


# ---------------------------------------------------------
# PROJECT ADMIN
# ---------------------------------------------------------
@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "slug", "featured", "created")
    list_editable = ("featured",)
    prepopulated_fields = {"slug": ("title",)}
    search_fields = ("title", "tech_stack")
    list_filter = ("featured", "created")
    ordering = ("-featured", "-created")


# ---------------------------------------------------------
# CONTACT MESSAGE ADMIN
# ---------------------------------------------------------
@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "created", "read")
    list_filter = ("read", "created")
    search_fields = ("name", "email", "subject")
    readonly_fields = ("created",)
    list_editable = ("read",)
    ordering = ("-created",)
