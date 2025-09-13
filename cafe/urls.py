from django.urls import path
from cafe.views import IndexView,AboutView,WishlistListView,ProductDetailView,MenuView,BookTableView,ContactView,OrderView,ToggleLikeView,WishlistCountView

urlpatterns = [
    path('', IndexView.as_view(), name="index"),
    path('about/', AboutView.as_view(), name="about"),
    path('Menu/', MenuView.as_view(), name="menu"),
    path('BookTable/', BookTableView.as_view(), name="booktable"),
    path('Contact/', ContactView.as_view(), name="contact"),
    path('Orders/',OrderView.as_view(),name='order'),
    path("toggle-like/<int:product_id>/", ToggleLikeView.as_view(), name="toggle_like"),
    path("wishlist-count/", WishlistCountView.as_view(), name="wishlist_count"),
    path("wishlist/list/", WishlistListView.as_view(), name="wishlist_list"),
    path("product/<int:pk>/", ProductDetailView.as_view(), name="product_detail"),
]