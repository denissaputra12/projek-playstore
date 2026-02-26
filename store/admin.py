from django.contrib import admin
from .models import Kategori, Game, Screenshot, Ulasan


@admin.register(Kategori)
class KategoriAdmin(admin.ModelAdmin):
    list_display = ['nama', 'ikon', 'warna', 'slug']
    prepopulated_fields = {'slug': ('nama',)}


class ScreenshotInline(admin.TabularInline):
    model = Screenshot
    extra = 1


class UlasanInline(admin.TabularInline):
    model = Ulasan
    extra = 1


@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ['nama', 'developer', 'kategori', 'rating', 'harga', 'unggulan', 'baru']
    list_filter = ['kategori', 'unggulan', 'baru', 'batas_usia']
    search_fields = ['nama', 'developer', 'deskripsi']
    prepopulated_fields = {'slug': ('nama',)}
    list_editable = ['unggulan', 'baru']
    inlines = [ScreenshotInline, UlasanInline]


@admin.register(Ulasan)
class UlasanAdmin(admin.ModelAdmin):
    list_display = ['nama_pengguna', 'game', 'bintang', 'tanggal']
    list_filter = ['bintang']
