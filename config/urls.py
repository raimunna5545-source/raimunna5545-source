from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('signup/', views.signup, name='signup'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('', views.home, name='home'),
    path('worker-register/', views.worker_register, name='worker_register'),
    path('workers/', views.worker_list, name='worker_list'),
    path('contractor-register/', views.contractor_register, name='contractor_register'),
    path('contractors/', views.contractor_list, name='contractor_list'),
]
