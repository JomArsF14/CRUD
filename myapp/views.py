import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Student


@csrf_exempt
def create_student(request):
    if request.method == "POST":
        data = json.loads(request.body)

        student = Student.objects.create(
            name=data["name"],
            age=data["age"],
            course=data["course"]
        )

        return JsonResponse({
            "message": "Student created successfully",
            "id": student.id
        })


@csrf_exempt
def get_students(request):
    if request.method == "GET":
        students = list(Student.objects.values())
        return JsonResponse(students, safe=False)


@csrf_exempt
def get_student(request, id):
    try:
        student = Student.objects.get(id=id)
        return JsonResponse({
            "id": student.id,
            "name": student.name,
            "age": student.age,
            "course": student.course
        })
    except Student.DoesNotExist:
        return JsonResponse({"error": "Student not found"}, status=404)


@csrf_exempt
def update_student(request, id):
    if request.method == "PUT":
        try:
            student = Student.objects.get(id=id)
            data = json.loads(request.body)

            student.name = data.get("name", student.name)
            student.age = data.get("age", student.age)
            student.course = data.get("course", student.course)
            student.save()

            return JsonResponse({"message": "Student updated successfully"})
        except Student.DoesNotExist:
            return JsonResponse({"error": "Student not found"}, status=404)


@csrf_exempt
def delete_student(request, id):
    if request.method == "DELETE":
        try:
            student = Student.objects.get(id=id)
            student.delete()
            return JsonResponse({"message": "Student deleted successfully"})
        except Student.DoesNotExist:
            return JsonResponse({"error": "Student not found"}, status=404)