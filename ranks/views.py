import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from ranks.models import Category


# Create your views here.
def get_categories(request):
    categories = [c.to_dict() for c in Category.objects.all()]
    return JsonResponse({'categories': categories})


@csrf_exempt
def create_category(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Método no permitido'}, status=405)

    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({'error': 'JSON inválido'}, status=400)


    category = Category.objects.create(
        name=data.get('name'),
        description=data.get('description'),
        logo=data.get('logo')
    )


    return JsonResponse(category.to_dict(), status=201)




def update_category(request, category_id):
    if request.method != 'PUT':
        return JsonResponse({'error': 'Método no permitido'}, status=405)

    try:
        category = Category.objects.get(id=category_id)
    except Category.DoesNotExist:
        return JsonResponse({'error': 'Categoría no encontrada'}, status=404)

    data = json.loads(request.body)
    category.name = data.get('name', category.name)
    category.description = data.get('description', category.description)
    category.logo = data.get('logo', category.logo)
    category.save()

    return JsonResponse({
        'id': category.id,
        'name': category.name,
        'description': category.description,
        'logo': category.logo
    })


def delete_category(request, category_id):
    if request.method != 'DELETE':
        return JsonResponse({'error': 'Método no permitido'}, status=405)

    try:
        category = Category.objects.get(id=category_id)
    except Category.DoesNotExist:
        return JsonResponse({'error': 'Categoría no encontrada'}, status=404)

    category.delete()
    return JsonResponse({'message': 'Categoría eliminada'})