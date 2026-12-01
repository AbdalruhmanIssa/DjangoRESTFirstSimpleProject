from django.http import HttpResponse
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_POST, require_http_methods

from . import services

# Views act like controllers: read the request, call a service, return a response.


def dex(request):
    return HttpResponse('Hello, world. Youre at the messi dex.')


@csrf_exempt                 # API clients (Postman, JS, mobile) don't send CSRF tokens
@require_POST                # any other method gets 405 Method Not Allowed
def calculate(request):
    # Read the JSON body, e.g. {"num1": 5, "num2": 3}
    try:
        data = json.loads(request.body)
        num1 = int(data.get('num1', 0))
        num2 = int(data.get('num2', 0))
    except (json.JSONDecodeError, ValueError, TypeError, AttributeError):
        return JsonResponse({'error': 'Send JSON like {"num1": 5, "num2": 3}'}, status=400)

    result = services.calculate(num1, num2)
    return JsonResponse({'num1': num1, 'num2': num2, 'result': result})


@csrf_exempt
@require_POST
def CreateProduct(request):
    # Read the JSON body, e.g. {"title": "Product 1", "description": "A great product", "price": 19.99, "inventory": 10}
    try:
        data = json.loads(request.body)
        title = data.get('title', '')
        description = data.get('description', '')
        price = float(data.get('price', 0))
        inventory = int(data.get('inventory', 0))
    except (json.JSONDecodeError, ValueError, TypeError, AttributeError):
        return JsonResponse({'error': 'Send JSON like {"title": "Product 1", "description": "A great product", "price": 19.99, "inventory": 10}'}, status=400)

    product = services.create_product(title, description, price, inventory)
    return JsonResponse({'message': 'Product created successfully', 'product_id': product.id})


@require_GET
def get_product(request):
    # Read ?id=1 from the URL query string
    product_id = request.GET.get('id')
    if not product_id or not product_id.isdigit():
        return JsonResponse({'error': 'Send a number like ?id=1'}, status=400)

    product = services.get_product(int(product_id))
    if product is None:
        return JsonResponse({'error': 'Product not found'}, status=404)
    return JsonResponse(services.product_to_dict(product))


@require_GET
def get_all_products(request):
    products = services.get_all_products()
    return JsonResponse({'products': [services.product_to_dict(p) for p in products]})


@csrf_exempt                          # DELETE is CSRF-checked like POST
@require_http_methods(["DELETE"])     # Django has no require_DELETE
def delete_product(request):
    # Read ?id=1 from the URL query string
    product_id = request.GET.get('id')
    if not product_id or not product_id.isdigit():
        return JsonResponse({'error': 'Send a number like ?id=1'}, status=400)

    success = services.delete_product(int(product_id))
    if not success:
        return JsonResponse({'error': 'Product not found'}, status=404)
    return JsonResponse({'message': 'Product deleted successfully'})
@csrf_exempt
@require_http_methods(["PUT"])     # Django has no require_PUT
def update_product(request):
    # Read ?id=1 from the URL query string
    product_id = request.GET.get('product_id')
    if not product_id or not product_id.isdigit():
        return JsonResponse({'error': 'Send a number like ?id=1'}, status=400)

    # Read the JSON body (no id here), e.g. {"title": "Updated Product", "description": "Updated description", "price": 29.99, "inventory": 5}
    try:
        data = json.loads(request.body)
        title = data.get('title')
        description = data.get('description')
        price = data.get('price')
        inventory = data.get('inventory')
    except (json.JSONDecodeError, ValueError, TypeError, AttributeError):
        return JsonResponse({'error': 'Send JSON like {"title": "Updated Product", "description": "Updated description", "price": 29.99, "inventory": 5}'}, status=400)

    success = services.update_product(int(product_id), title, description, price, inventory)
    if not success:
        return JsonResponse({'error': 'Product not found'}, status=404)
    return JsonResponse({'message': 'Product updated successfully'})
#check