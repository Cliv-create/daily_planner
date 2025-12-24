from django.shortcuts import render

def index(request):
    tasks = [
        {'title': 'Утренняя пробежка', 'time': '07:00', 'completed': True, 'category': 'Здоровье'},
        {'title': 'Выпить витамины', 'time': '07:30', 'completed': True, 'category': 'Здоровье'},
        {'title': 'Командный созвон', 'time': '10:00', 'completed': False, 'category': 'Работа'},
        {'title': 'Починить баг', 'time': '11:30', 'completed': False, 'category': 'Работа'},
        {'title': 'Написать отчёт', 'time': '16:00', 'completed': False, 'category': 'Работа'},
        {'title': 'Купить продукты', 'time': '18:00', 'completed': False, 'category': 'Личное'},
        {'title': 'Почитать книгу', 'time': '21:00', 'completed': False, 'category': 'Личное'},
    ]

    tasks_sorted = sorted(tasks, key=lambda x: x['category'])

    # Pass list to the template
    return render(request, 'planner.html', {'tasks': tasks_sorted})