"""
URL configuration for tracking_sales project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from maps import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.show_map, name="home"),
    path('map/', views.show_map, name="show-map"),
    path('update-location/', views.update_location, name="update-location"),
    path('get-sales-locations/', views.get_sales_locations, name="get-sales-locations"),
    path('dashboard-admin/', views.dashboard_admin, name="dashboard-admin"),
    path('add-target-api/', views.add_target_api, name="add-target-api"),
    path('get-targets/', views.get_targets, name="get-targets"),
    path('delete-target/<int:target_id>/', views.delete_target_api, name="delete-target"),
    path('get-sales-history/<int:sales_id>/', views.get_sales_history, name="get-sales-history"),

]
