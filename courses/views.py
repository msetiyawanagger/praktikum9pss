from django.shortcuts import render, get_object_or_404
from .models import Course, Lesson, Assignment

def course_list(request):
    courses = Course.objects.all()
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