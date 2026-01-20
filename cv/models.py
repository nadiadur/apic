from django.db import models

class CV(models.Model):
    name = models.CharField(max_length=100)
    profession = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    summary = models.TextField()
    photo = models.ImageField(
        upload_to='cv_photos/',
        blank=True,
        null=True
    )
    def __str__(self):
        return self.name


class Education(models.Model):
    cv = models.ForeignKey(
        CV,
        on_delete=models.CASCADE,
        related_name='educations'
    )
    start_year = models.CharField(max_length=10)
    end_year = models.CharField(max_length=10)
    degree = models.CharField(max_length=200)
    institution = models.CharField(max_length=200)
    gpa = models.DecimalField(max_digits=3, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return f"{self.degree} - {self.institution}"


class Skill(models.Model):
    cv = models.ForeignKey(
        CV,
        on_delete=models.CASCADE,
        related_name='skills'
    )
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.name


class Project(models.Model):
    cv = models.ForeignKey(
        CV,
        on_delete=models.CASCADE,
        related_name='projects'
    )
    title = models.CharField(max_length=200)
    description = models.TextField()
    tech_stack = models.CharField(max_length=200, blank=True, null=True)
    semester = models.CharField(max_length=50, blank=True, null=True)
    image1 = models.ImageField(upload_to='project_images/', blank=True, null=True)
    image2 = models.ImageField(upload_to='project_images/', blank=True, null=True)
    image3 = models.ImageField(upload_to='project_images/', blank=True, null=True)

    def __str__(self):
        return self.title


class OrganizationExperience(models.Model):
    cv = models.ForeignKey(
        CV,
        on_delete=models.CASCADE,
        related_name='organizations'
    )
    role = models.CharField(max_length=200)
    organization = models.CharField(max_length=200)
    period = models.CharField(max_length=50)
    description = models.TextField()

    def __str__(self):
        return f"{self.role} - {self.organization}"
