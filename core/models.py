from django.db import models
from django.utils import timezone


# ---------------------------------------------------------
# HERO SECTION
# ---------------------------------------------------------
class Hero(models.Model):
    name = models.CharField(max_length=150)
    tagline = models.CharField(max_length=250, blank=True)
    short_intro = models.TextField(blank=True)
    background_image = models.ImageField(upload_to='hero/', blank=True, null=True)
    show = models.BooleanField(default=True)

    def __str__(self):
        return f"Hero: {self.name}"


# ---------------------------------------------------------
# ABOUT SECTION
# ---------------------------------------------------------
class AboutSection(models.Model):
    title = models.CharField(max_length=200, default="About Me")
    bio = models.TextField()
    profile_image = models.ImageField(upload_to='about/', blank=True, null=True)

    def __str__(self):
        return "About Section"


# ---------------------------------------------------------
# SKILLS
# ---------------------------------------------------------
class Skill(models.Model):
    name = models.CharField(max_length=150)
    level = models.PositiveSmallIntegerField(
        default=80,
        help_text="Percentage between 1–100"
    )

    def __str__(self):
        return f"{self.name} ({self.level}%)"


# ---------------------------------------------------------
# SERVICES
# ---------------------------------------------------------
class Service(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    icon = models.CharField(
        max_length=100,
        blank=True,
        help_text="Add HTML icons like <i class='fa fa-code'></i> or emojis"
    )

    def __str__(self):
        return self.title


# ---------------------------------------------------------
# PROJECTS
# ---------------------------------------------------------
class Project(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=250, unique=True)
    description = models.TextField()
    tech_stack = models.CharField(max_length=300, blank=True)
    image = models.ImageField(upload_to='projects/')
    demo_link = models.URLField(blank=True)
    github_link = models.URLField(blank=True)
    featured = models.BooleanField(default=False)
    created = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['-featured', '-created']

    def __str__(self):
        return self.title


# ---------------------------------------------------------
# CONTACT MESSAGES
# ---------------------------------------------------------
class ContactMessage(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    subject = models.CharField(max_length=200, blank=True)
    message = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    read = models.BooleanField(default=False)

    def __str__(self):
        return f"Message from {self.name}"

    class Meta:
        ordering = ['-created']
