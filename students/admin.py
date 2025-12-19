from django.contrib import admin
from .models import Branch, Category, Student, Attendance

admin.site.register(Branch)
admin.site.register(Category)
admin.site.register(Student)
admin.site.register(Attendance)
