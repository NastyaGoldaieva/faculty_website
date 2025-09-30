from django.shortcuts import render, get_object_or_404
from .models import MainPageContent, Program, Department, Teacher

def main_page(request):
    main_content = MainPageContent.objects.first()
    return render(request, "faculty_site/index.html", {"main_content": main_content})

def program_list(request):
    programs = Program.objects.all()
    return render(request, "faculty_site/programs_list.html", {"programs": programs})

def program_detail(request, pk):
    program = get_object_or_404(Program, pk=pk)
    disciplines = program.disciplines.all()
    return render(request, "faculty_site/program_detail.html", {"program": program, "disciplines": disciplines})

def department_list(request):
    departments = Department.objects.all()
    return render(request, "faculty_site/departments_list.html", {"departments": departments})

def department_detail(request, pk):
    department = get_object_or_404(Department, pk=pk)
    teachers = Teacher.objects.filter(department=department)
    graduate_programs = Program.objects.filter(graduate_department=department)
    return render(request, "faculty_site/department_detail.html", {
        "department": department,
        "teachers": teachers,
        "graduate_programs": graduate_programs
    })