from django.shortcuts import render

# Sample student data
students = {
    "John": "85%",
    "Alice": "92%",
    "Ravi": "78%"
}

def home(request):
    return render(request, 'home.html', {'students': students})

def result(request, name):
    student_result = students.get(name)

    return render(request, 'result.html', {
        'name': name,
        'result': student_result
    })