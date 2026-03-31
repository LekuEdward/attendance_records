from django.shortcuts import render
from django.shortcuts import render, redirect, get_object_or_404
from .models import StudentAttendance

# Create your views here.
def index(request):
    students = StudentAttendance.objects.all()
    context = {
        "students": students
        }
    return render(request, "index.html", context)

def create(request):
    if request.method == "POST":
        body = request.POST

        s_name = body.get("name")
        s_student_id = body.get("student_id")
        s_is_present = body.get("is_present")
        s_date = body.get("date")

        new_student = StudentAttendance(
            name = s_name,
            student_id = s_student_id,
            is_present = True if s_is_present == "on" else False,
            date = s_date
        )

        new_student.save()
        return redirect("/")

    return render(request, "create.html")

def update(request, pk):
    student = get_object_or_404(StudentAttendance, pk=pk)
    checked = "checked" if student.is_present else ""
    context ={
        "student": student,
        "checked": checked
    }
    if request.method == "POST":
        student.name = request.POST.get("name")
        student.student_id = request.POST.get("student_id")
        student.is_present = request.POST.get("is_present") == "on"
        student.date = request.POST.get("date")
        student.save()
        return redirect("/")

    return render(request, "update.html", context)

def detail(request, pk):
    student = get_object_or_404(StudentAttendance, pk=pk)
    status = "Present" if student.is_present else "Absent"
    context ={
        "student": student,
        "status":status
    }
    return render(request, "detail.html", context)

def delete(request, pk):
    student = get_object_or_404(StudentAttendance, pk=pk)
    context ={
        "student": student
    }
    if request.method == "POST":
        student.delete()
        return redirect("/")
    return render(request, "delete.html", context)

