from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from myapp.models import Person


def index(request):
    all_person = Person.objects.all().order_by("id")
    return render(request, "index.html", {"all_person": all_person})


def about(request):
    return render(request, "about.html")


def form(request):
    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")

        if name and age:
            Person.objects.create(name=name, age=age)
            messages.success(request, "บันทึกข้อมูลเรียบร้อยแล้ว ✅")
            return redirect("index")

    return render(request, "form.html")


def edit_person(request, id):
    person = get_object_or_404(Person, id=id)

    if request.method == "POST":
        person.name = request.POST.get("name")
        person.age = request.POST.get("age")
        person.save()
        messages.success(request, "แก้ไขข้อมูลเรียบร้อยแล้ว ✅")
        return redirect("index")

    return render(request, "form.html", {"person": person})



def delete_person(request, id):
    person = get_object_or_404(Person, id=id)
    person.delete()
    messages.success(request, "ลบข้อมูลเรียบร้อยแล้ว 🗑️")
    return redirect("index")


