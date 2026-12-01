"""Business logic for the messi app.

Views (like ASP.NET controllers) handle HTTP: reading the request and returning a response.
Services hold the logic and database work, so they know nothing about HTTP.
"""
from .models import Product


def product_to_dict(product):
    return {
        'id': product.id,
        'title': product.title,
        'description': product.description,
        'price': str(product.price),
        'inventory': product.inventory,
        'created_at': product.created_at.isoformat(),
    }


def calculate(num1, num2):
    return num1 + num2


def create_product(title, description, price, inventory):
    product = Product(title=title, description=description, price=price, inventory=inventory) # in ASP: new Product { Title = title, Description = description, Price = price, Inventory = inventory }
    product.save()
    return product


def get_product(product_id):
    """Return the product, or None if it doesn't exist."""
    return Product.objects.filter(id=product_id).first() # in ASP: await _set.FindAsync(id) or _set.FirstOrDefaultAsync(p => p.Id == id)


def get_all_products():
    return list(Product.objects.all()) # in ASP: await _set.ToListAsync()

def delete_product(product_id):
    """Delete the product with the given ID. Return True if deleted, False if not found."""
    product = get_product(product_id)
    if product is None:
        return False
    product.delete() # in ASP: _set.Remove(product); await _context.SaveChangesAsync();
    return True
def update_product(product_id, title=None, description=None, price=None, inventory=None):
    """Update the product with the given ID. Return True if updated, False if not found."""
    product = get_product(product_id)
    if product is None:
        return False
    if title is not None:
        product.title = title
    if description is not None:
        product.description = description
    if price is not None:
        product.price = price
    if inventory is not None:
        product.inventory = inventory
    product.save() # in ASP: await _context.SaveChangesAsync();
    return True
