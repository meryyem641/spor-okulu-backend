from django.db import models

# -----------------------------------------
# BRANŞ MODELİ
# -----------------------------------------
class Branch(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


# -----------------------------------------
# KATEGORİ MODELİ (Yaş Grubu)
# -----------------------------------------
class Category(models.Model):
    name = models.CharField(max_length=100)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, related_name='categories')

    def __str__(self):
        return f"{self.branch.name} - {self.name}"


# -----------------------------------------
# ÖĞRENCİ MODELİ
# -----------------------------------------
class Student(models.Model):
    full_name = models.CharField(max_length=100)
    birth_year = models.IntegerField()
    parent_name = models.CharField(max_length=100)
    parent_phone = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return self.full_name


class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    status = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.student.full_name} - {self.date} - {'Geldi' if self.status else 'Gelmedi'}"





