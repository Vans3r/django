from django.shortcuts import render

DATA = {
    'omlet': {
        'яйца, шт': 2,
        'молоко, л': 0.1,
        'соль, ч.л.': 0.5,
    },
    'pasta': {
        'макароны, г': 0.3,
        'сыр, г': 0.05,
    },
    'buter': {
        'хлеб, ломтик': 1,
        'колбаса, ломтик': 1,
        'сыр, ломтик': 1,
        'помидор, ломтик': 1,
    },
    # можете добавить свои рецепты ;)
}

def home(request):
    context = {'hello' : 'Привет! выбери нужный рецепт'}


    return render(request, 'calculator/home.html', context)

def omlet(request):
    number = int(request.GET.get('servings', '1'))
    context = {'recipe': {
        'яйца, шт': 2*number,
        'молоко, л': 0.1*number,
        'соль, ч.л.': 0.5*number,
    }}
    return render(request, 'calculator/index.html', context)

def pasta(request):
    number = int(request.GET.get('servings', '1'))
    context = {'recipe': {
        'макароны, г': 0.3*number,
        'сыр, г': 0.05*number,
    }
    }
    return render(request, 'calculator/index.html', context)

def buter(request):
    number = int(request.GET.get('servings', '1'))
    context = {'recipe': {
        'хлеб, ломтик': 1*number,
        'колбаса, ломтик': 1*number,
        'сыр, ломтик': 1*number,
        'помидор, ломтик': 1*number,
    }}
    return render(request, 'calculator/index.html', context)

# Напишите ваш обработчик. Используйте DATA как источник данных
# Результат - render(request, 'calculator/index.html', context)
# В качестве контекста должен быть передан словарь с рецептом:
# context = {
#   'recipe': {
#     'ингредиент1': количество1,
#     'ингредиент2': количество2,
#   }
# }
