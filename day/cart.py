from .models import CartItem, Post

class Cart:
    def __init__(self, request):
        self.session = request.session
        self.request = request
        self.user = request.user

        # Get the current session cart if it exists
        cart = self.session.get('session_key')

        # If no cart in session, create a new empty one
        if 'session_key' not in request.session:
            cart = self.session['session_key'] = {}

        # If user is authenticated, sync with database
        if self.user.is_authenticated:
            db_cart_items = CartItem.objects.filter(user=self.user)
            for item in db_cart_items:
                product_id = str(item.product.id)
                if product_id not in cart:
                    cart[product_id] = {
                        'price': str(item.product.price),
                        'quantity': item.quantity
                    }
                else:
                    # If item exists in both, session takes precedence or we merge
                    # For now, let's just ensure database items are represented
                    pass
        
        # Make sure cart is available across all views/pages
        self.cart = cart

    def add(self, product, quantity=1):
        product_id = str(product.id)

        # Logic
        if product_id in self.cart:
            self.cart[product_id]['quantity'] = self.cart[product_id].get('quantity', 0) + quantity
        else:
            self.cart[product_id] = {
                'price': str(product.price),
                'quantity': quantity
            }

        if self.user.is_authenticated:
            item, created = CartItem.objects.get_or_create(user=self.user, product=product)
            if not created:
                item.quantity += quantity
            else:
                item.quantity = quantity
            item.save()

        self.save()

    def __len__(self):
        """
        Count all items in the cart
        """
        return sum(item['quantity'] for item in self.cart.values())

    def __iter__(self):
        """
        Iterate over the items in the cart and get the products from the database
        """
        product_ids = self.cart.keys()
        # get the product objects and add them to the cart
        products = Post.objects.filter(id__in=product_ids)

        cart = self.cart.copy()

        for product in products:
            cart[str(product.id)]['product'] = product

        for item in cart.values():
            if 'product' in item:
                item['total_price'] = float(item['price']) * item['quantity']
                yield item

    def save(self):
        self.session.modified = True

    def remove(self, product):
        """
        Delete item from cart
        """
        product_id = str(product.id)
        if product_id in self.cart:
            del self.cart[product_id]
            if self.request.user.is_authenticated:
                CartItem.objects.filter(user=self.request.user, product=product).delete()
            self.save()

    def update(self, product, quantity):
        """
        Update item quantity
        """
        product_id = str(product.id)
        if product_id in self.cart:
            self.cart[product_id]['quantity'] = int(quantity)
            if self.request.user.is_authenticated:
                item, created = CartItem.objects.get_or_create(user=self.request.user, product=product)
                item.quantity = int(quantity)
                item.save()
            self.save()

    def get_total_price(self):
        return sum(float(item['price']) * item['quantity'] for item in self.cart.values())
