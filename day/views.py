from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, JsonResponse
from .models import Post, Cate, Order
from .forms import Login, RegisterForm, ProductForm
from django.core.paginator import Paginator
from django.contrib import messages
from .cart import Cart
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required, user_passes_test

def is_superuser(user):
    return user.is_superuser

@user_passes_test(is_superuser)
def owner_dashboard(request):
    products = Post.objects.all().order_by('-created_at')
    return render(request, 'owner_dashboard.html', {'products': products})

@user_passes_test(is_superuser)
def product_add(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('owner_dashboard')
    else:
        form = ProductForm()
    return render(request, 'product_form.html', {'form': form, 'title': 'Add Product'})

@user_passes_test(is_superuser)
def product_edit(request, pk):
    product = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect('owner_dashboard')
    else:
        form = ProductForm(instance=product)
    return render(request, 'product_form.html', {'form': form, 'title': 'Edit Product'})

@user_passes_test(is_superuser)
def product_delete(request, pk):
    product = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        product.delete()
        return redirect('owner_dashboard')
    return render(request, 'product_confirm_delete.html', {'product': product})

# Create your views here.
def home(request):
    title = "Home"  # Corrected variable
    return render(request, "home.html", {"title": title})

def product(request):
    all_posts = Post.objects.all()
    paginator = Paginator(all_posts, 12)
    page_no = request.GET.get('page')
    page_obj = paginator.get_page(page_no)
    return render(request, "Product.html", {"title": "Product", "page_obj": page_obj})

def detail(request, id):
    post = Post.objects.get(pk=id)
    return render(request, 'detail.html', {"item": post})

def item(request):
    posts = Post.objects.all()
    return render(request, 'item.html', {"title": "Item", "item": posts})

def category_view(request, id):
    posts = Post.objects.filter(cate_id=id)  # Filter by cate_id
    return render(request, f"{id}.html", {"title": f"Category {id}", "item": posts})
def register(request):
    form = RegisterForm()
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            messages.success(request,"Succesfully Created ")
            return redirect("login")
    return render(request, "register.html", {"form": form})
def login(request):
    form = Login()
    if request.method =="POST":
        form = Login(request.POST) 
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(username=username,password=password)
            if user is not None:
                auth_login(request,user)
                next_url = request.GET.get('next', 'dashboard')
                return redirect(next_url)
    return render(request,'login.html', {"form": form})
def cart_add(request):
    # Get the cart
    cart = Cart(request)

    # test for POST
    if request.POST.get('action') == 'post':
        # Get stuff
        product_id = int(request.POST.get('product_id'))
        product_qty = int(request.POST.get('product_qty', 1))

        # lookup product in DB
        product = get_object_or_404(Post, id=product_id)

        # Save to session
        cart.add(product=product, quantity=product_qty)

        # Return response
        response = JsonResponse({'Product Name: ': product.name})
        return response

def cart_delete(request):
    cart = Cart(request)
    if request.POST.get('action') == 'post':
        product_id = int(request.POST.get('product_id'))
        product = get_object_or_404(Post, id=product_id)
        cart.remove(product=product)
        return JsonResponse({'product': product_id})

def cart_update(request):
    cart = Cart(request)
    if request.POST.get('action') == 'post':
        product_id = int(request.POST.get('product_id'))
        product_qty = int(request.POST.get('product_qty'))
        product = get_object_or_404(Post, id=product_id)
        cart.update(product=product, quantity=product_qty)
        return JsonResponse({'qty': product_qty})

    return JsonResponse({'error': 'Invalid request'}, status=400)
@login_required(login_url='login')
def dashboard(request):
    user_orders = Order.objects.filter(user=request.user).order_by('-order_date')
    total_spent = sum(order.total_amount for order in user_orders)
    cart_items = len(Cart(request))
    stats = [
        {'label': 'My Orders', 'value': user_orders.count()},
        {'label': 'Total Spent', 'value': f"${total_spent:,.2f}"},
        {'label': 'Cart Items', 'value': cart_items},
        {'label': 'Member Since', 'value': request.user.date_joined.strftime('%b %d, %Y')},
    ]
    return render(request, 'dashboard.html', {
        'stats': stats,
        'recent_orders': user_orders[:6],
        'blog_title': 'My Dashboard'
    })
def logout(request):
    auth_logout(request)
    return render(request,"Home.html")
def cart_summary(request):
    cart = Cart(request)
    return render(request, "cart.html", {"cart_items": cart, "title": "Shopping Cart", "total": cart.get_total_price()})

def one(request):
    posts = Post.objects.all()
    return render(request, "1.html", {'item': posts})  # Pass the posts as 'item'
def two(request):
    posts = Post.objects.all()
    return render(request,"2.html")
def three(request):
    posts = Post.objects.all()
    return render(request,"3.html")
def four(request):
    posts = Post.objects.all()
    return render(request,"4.html")
def five(request):
    posts = Post.objects.all()
    return render(request,"5.html")
def six(request):
    posts = Post.objects.all()
    return render(request,"6.html")
def map(request):
    return render(request,"map.html")