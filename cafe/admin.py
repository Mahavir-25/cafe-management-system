from django.contrib import admin
from .models import Customer
from .models import Product
@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    # Show fields in list page
    list_display = ('id', 'user', 'phone', 'address')
    
    # Make username clickable
    list_display_links = ('id', 'user')
    
    # Add search bar
    search_fields = ('user__username', 'phone', 'address')
    
    # Add sidebar filter
    list_filter = ('user__is_active',)
    
    ordering = ('id',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    # Columns to show in the list view
    list_display = ('id', 'name', 'category', 'price', 'description', 'image_preview')

    # Make some fields clickable
    list_display_links = ('id', 'name')

    # Add search bar (searchable fields)
    search_fields = ('name', 'description', 'category')

    # Add sidebar filters
    list_filter = ('category', 'price')

    # Ordering
    ordering = ('id',)

    # Optional: read-only image preview in admin
    def image_preview(self, obj):
        if obj.image:
            return f'<img src="{obj.image.url}" style="width:60px; height:60px; object-fit:cover; border-radius:6px;" />'
        return "No Image"
    image_preview.allow_tags = True
    image_preview.short_description = "Image"
