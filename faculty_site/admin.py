from django.contrib import admin
from .models import Department, Program, Teacher, MainPageContent, Discipline

admin.site.register(Department)
admin.site.register(Program)
admin.site.register(Teacher)
admin.site.register(MainPageContent)
admin.site.register(Discipline)