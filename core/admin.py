from django.contrib import admin
from .models import Subject, Teacher, Class,Student

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ("name","description")
    search_fields = ("name",)

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ("first_name","last_name")
    list_filter = ("subject",)
    search_fields = ("first_name","last_name")

@admin.register(Class)
class ClassAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("first_name","last_name")
    list_filter = ("class",)
    search_fields = ("first_name","last_name")