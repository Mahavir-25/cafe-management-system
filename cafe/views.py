
from django.shortcuts import render
from django.views.generic import TemplateView,DetailView
from django.views.generic import ListView
from cafe.models import Product
from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.urls import reverse_lazy





class ProductDetailView(DetailView):
    model = Product
    template_name = "cafe/product_details.html"  
    context_object_name = "product"

class WishlistListView(TemplateView):
    def get(self, request, *args, **kwargs):
        products = Product.objects.filter(liked=True)  
        product_data = [
            {
                "id": item.id,
                "name": item.name,
                "price": f"₹{item.price}",
                "image": item.image.url if item.image else "",
            }
            for item in products
        ]
        return JsonResponse({"products": product_data})
class WishlistCountView(TemplateView):
    def get(self, request):
        count = Product.objects.filter(liked=True).count()
        return JsonResponse({"count": count})

    
@method_decorator(csrf_exempt, name="dispatch")
class ToggleLikeView(TemplateView):
    def post(self, request, product_id, *args, **kwargs):
        try:
            product = Product.objects.get(id=product_id)
            product.liked = not product.liked   # toggle True/False
            product.save()
            return JsonResponse({"success": True, "liked": product.liked})
        except Product.DoesNotExist:
            return JsonResponse({"success": False, "error": "Product not found"})
    
class ProductListView(ListView):
    model = Product
    template_name = "header.html"
    context_object_name = "products"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["wishlist_count"] = Product.objects.filter(liked=True).count()
        return context

class IndexView( TemplateView):
    LOGIN_URL = '/login/'
    template_name = "cafe/index.html"
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['products'] = Product.objects.all() 
        return context
class MenuView(TemplateView):
    template_name = "cafe/menu.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # Group products by category
        categories = dict(Product.CATEGORY_CHOICES)
        products_by_category = {}

        for key, label in categories.items():
            products_by_category[label] = Product.objects.filter(category=key)

        context['products_by_category'] = products_by_category
        return context

class AboutView( TemplateView):
      
    template_name = "cafe/about.html"
class ContactView( TemplateView):
      
    template_name = "cafe/contact.html"
class BookTableView( TemplateView):
      
    template_name = "cafe/bookTable.html"
class OrderView( TemplateView):
      
    template_name = "cafe/order.html"  

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['products'] = Product.objects.all() 
        return context
class ProductListView( ListView):
      
    model = Product
    template_name = "cafe/Order.html"
    context_object_name = "products"