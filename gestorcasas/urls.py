from django.contrib import admin
from django.urls import path

from casas import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('rutajson', views.obtener_casas),
    path('casas/', views.casas_list),
    path('casas/<int:id>', views.casas_detail),
]
