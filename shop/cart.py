
from decimal import Decimal
class Cart:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get('cart')
        if not cart:
            cart = self.session['cart'] = {}
        self.cart = cart
    def add(self, product, size, qty=1):
        key = f"{product.id}-{size}"
        if key not in self.cart:
            self.cart[key] = {
                'product_id': product.id,
                'name': product.name,
                'price': str(product.price),
                'size': size,
                'quantity': 0,
            }
        self.cart[key]['quantity'] += qty
        self.save()
    def update(self, key, qty):
        if key in self.cart:
            if qty <= 0: del self.cart[key]
            else: self.cart[key]['quantity'] = qty
            self.save()
    def remove(self, key):
        if key in self.cart:
            del self.cart[key]
            self.save()
    def items(self):
        for key, item in self.cart.items():
            price = Decimal(item['price'])
            qty = int(item['quantity'])
            yield {'key': key, **item, 'subtotal': price*qty}
    def total(self):
        return sum(Decimal(i['price']) * int(i['quantity']) for i in self.cart.values())
    def __len__(self):
        return sum(int(i['quantity']) for i in self.cart.values())
    def clear(self):
        self.session['cart'] = {}
        self.session.modified = True
    def save(self):
        self.session['cart'] = self.cart
        self.session.modified = True
