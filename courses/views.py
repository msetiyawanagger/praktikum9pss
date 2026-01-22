from django.core.cache import cache
from django.shortcuts import render, get_object_or_404
from django.views.decorators.cache import cache_page
from .models import Course, Lesson, Assignment
from django.db import connection
from django.db.models import Count
import time

def course_list(request):
    start = time.time()
    Course.objects.select_related('instructor').all() 
    # courses = Course.objects.select_related('instructor').all() \
    #     .annotate(total_lessons=Count("lessons")) \
    #     .prefetch_related("students").all()

    print("Execution time:", time.time() - start)
    result = Course.objects.filter(title='LMS').explain()
    print(result)
    courses = Course.objects.annotate(total_lessons=Count("lessons")).prefetch_related("students").all()
    return render(request, 'courses/course_list.html', {'courses': courses})

def course_detail(request, pk):
    course = get_object_or_404(Course, pk=pk)
    lessons = course.lessons.all()
    assignments = course.assignments.all()
    
    context = {
        'course': course,
        'lessons': lessons,
        'assignments': assignments,
    }
    return render(request, 'courses/course_detail.html', context)

def assignment_detail(request, pk):
    assignment = get_object_or_404(Assignment, pk=pk)
    submissions = assignment.submissions.all()
    
    context = {
        'assignment': assignment,
        'submissions': submissions,
    }
    return render(request, 'courses/assignment_detail.html', context)

def lesson_list(request):
    lessons = Lesson.objects.select_related('course').all()
    print(connection.queries) # logging query ke terminal
    return render(request, "lesson_list.html", {"lessons": lessons})

@cache_page(60 * 15) # cache selama 15 menit
def popular_courses(request):
    courses = Course.objects.order_by('-created_at')[:10]
    return render(request, "popular_courses.html", {"courses": courses})

def course_dashboard(request):
    courses = cache.get('dashboard_courses')
    
    if not courses:
        courses = Course.objects.order_by('-created_at')[:5]
        cache.set('dashboard_courses', courses, timeout=300) # cache 5 menit
        
    return render(request, "dashboard.html", {"courses": courses})

data = cache.get('popular_courses')
if not data:
    data = Course.objects.order_by('-created_at')[:10]
    cache.set('popular_courses', data, timeout=600)

def add_course(request):
    # ... kode penyimpanan Course baru
    cache.delete("dashboard_courses") # hapus cache agar ter-update