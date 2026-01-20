from django.contrib import admin
from .models import (
    CV,
    Education,
    Skill,
    Project,
    OrganizationExperience
)

admin.site.register(CV)
admin.site.register(Education)
admin.site.register(Skill)
admin.site.register(Project)
admin.site.register(OrganizationExperience)
