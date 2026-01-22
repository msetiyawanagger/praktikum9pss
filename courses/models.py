from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta

class Course(models.Model):
    title = models.CharField(max_length=100,  db_index=True)
    description = models.TextField()
    instructor = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        indexes = [
            models.Index(fields=["title", "instructor"]),
        ]
        constraints = [
            models.UniqueConstraint(fields=['title', 'instructor'], name='unique_course')
        ]

    def __str__(self):
        return self.title
        
class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="lessons")
    title = models.CharField(max_length=200)
    content = models.TextField()
    
    def __str__(self):
        return f"{self.course.title} - {self.title}"

class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    courses = models.ManyToManyField(Course, related_name="students")
    
    def __str__(self):
        return self.user.username

# Definisikan Custom Manager
class AssignmentManager(models.Manager):
    def active_assignments(self):
        # Filter tugas yang deadline-nya belum terlampaui
        return self.filter(deadline__gte=timezone.now())

class Assignment(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="assignments")
    title = models.CharField(max_length=200)
    deadline = models.DateTimeField()
    # Daftarkan Custom Manager di sini
    objects = AssignmentManager()
    
    def __str__(self):
        return f"{self.course.title} - {self.title}"

# ⭐ NEW: Submission (pengumpulan tugas mahasiswa)
class Submission(models.Model):
    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE, related_name="submissions")
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="submissions")
    file = models.FileField(upload_to="submissions/")
    grade = models.FloatField(null=True, blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('assignment', 'student') # 1 mahasiswa hanya 1 kali submit
        
    def __str__(self):
        return f"{self.student} - {self.assignment}"