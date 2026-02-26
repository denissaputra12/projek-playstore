from django.urls import path
from . import views

app_name = 'store'

urlpatterns = [
    path('', views.beranda, name='beranda'),
    path('games/', views.semua_game, name='semua_game'),
    path('cari/', views.cari_game, name='cari'),
    path('kategori/<slug:slug>/', views.kategori_game, name='kategori'),
    path('game/<slug:slug>/', views.detail_game, name='detail'),
]
