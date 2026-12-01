from django.db import models

class Profile(models.Model):
    full_name = models.CharField(max_length=150)
    title = models.CharField(max_length=150)             # profisaun
    photo = models.ImageField(upload_to='profile/', blank=True, null=True)
    photo = models.ImageField(upload_to='profile/', blank=True, null=True)
    about_photo = models.ImageField(upload_to='profile/', blank=True, null=True)
    short_intro = models.TextField()
    biography = models.TextField()
    birth_date = models.DateField(blank=True, null=True) # opsionál
    address = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.full_name


class Education(models.Model):
    institution = models.CharField(max_length=200)
    level = models.CharField(max_length=100)
    start_year = models.PositiveIntegerField()
    end_year = models.PositiveIntegerField(blank=True, null=True)

    class Meta:
        ordering = ['-start_year']

    def __str__(self):
        return f"{self.level} - {self.institution}"


class Skill(models.Model):
    name = models.CharField(max_length=100)
    level = models.PositiveIntegerField(default=50, help_text="0 - 100")

    def __str__(self):
        return self.name


class Project(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    technologies = models.CharField(max_length=200)
    link = models.URLField(blank=True)

    def __str__(self):
        return self.title


class Experience(models.Model):
    company = models.CharField(max_length=200)
    position = models.CharField(max_length=150)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ['-start_date']

    def __str__(self):
        return f"{self.position} - {self.company}"


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=150)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.subject}"
