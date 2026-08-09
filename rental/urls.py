from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('about/', views.about_view, name='about'),
    path('contact/', views.contact_view, name='contact'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile_view, name='profile'),
    path('dashboard/', views.dashboard_view, name='dashboard'),

    path('houses/', views.house_list_view, name='house_list'),
    path('houses/add/', views.add_house_view, name='add_house'),
    path('houses/my-houses/', views.my_houses_view, name='my_houses'),
    path('houses/<int:pk>/', views.house_detail_view, name='house_detail'),
    path('houses/<int:pk>/edit/', views.edit_house_view, name='edit_house'),
    path('houses/<int:pk>/delete/', views.delete_house_view, name='delete_house'),

    path('favorites/', views.favorites_view, name='favorites'),
    path('favorites/toggle/<int:pk>/', views.toggle_favorite_view, name='toggle_favorite'),

    path('rental-request/<int:pk>/', views.send_rental_request_view, name='send_rental_request'),
    path('my-requests/', views.my_requests_view, name='my_requests'),
    path('my-requests/<int:pk>/cancel/', views.cancel_request_view, name='cancel_request'),

    path('owner/requests/', views.received_requests_view, name='received_requests'),
    path('owner/requests/<int:pk>/approve/', views.approve_request_view, name='approve_request'),
    path('owner/requests/<int:pk>/reject/', views.reject_request_view, name='reject_request'),
]