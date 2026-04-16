from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("details/", views.product, name="product"),
    path("details/product/<int:id>/", views.detail, name="detail"),
    path("details/item/", views.item, name="item"),
    path("register/", views.register, name="register"),
    path("login/", views.login, name="login"),
    path("1", views.one, name="one"),
    path("2", views.two, name="two"),
    path("3", views.three, name="three"),
    path("4", views.four, name="four"),
    path("5", views.five, name="five"),
    path("6", views.six, name="six"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("logout/", views.logout, name="logout"),
    path("map/", views.map, name="map"),
    path("cart/", views.cart_summary, name="cart_summary"),
    path("cart/delete/", views.cart_delete, name="cart_delete"),
    path("cart/update/", views.cart_update, name="cart_update"),
    path("add/", views.cart_add, name="cart_add"),
    path("owner/dashboard/", views.owner_dashboard, name="owner_dashboard"),
    path("owner/add/", views.product_add, name="product_add"),
    path("owner/edit/<int:pk>/", views.product_edit, name="product_edit"),
    path("owner/delete/<int:pk>/", views.product_delete, name="product_delete"),
    path("details/<int:id>/", views.category_view, name="category_view"),  # Updated line
]
