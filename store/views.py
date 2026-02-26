from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Game, Kategori, Ulasan


def beranda(request):
    games_unggulan = Game.objects.filter(unggulan=True)[:6]
    games_baru = Game.objects.filter(baru=True)[:8]
    games_gratis = Game.objects.filter(harga=0).order_by('-rating')[:8]
    games_berbayar = Game.objects.filter(harga__gt=0).order_by('-rating')[:8]
    kategori_list = Kategori.objects.all()
    semua_games = Game.objects.all()[:12]

    context = {
        'games_unggulan': games_unggulan,
        'games_baru': games_baru,
        'games_gratis': games_gratis,
        'games_berbayar': games_berbayar,
        'kategori_list': kategori_list,
        'semua_games': semua_games,
    }
    return render(request, 'store/beranda.html', context)


def detail_game(request, slug):
    game = get_object_or_404(Game, slug=slug)
    ulasan_list = game.ulasan.all()[:5]
    games_serupa = Game.objects.filter(
        kategori=game.kategori
    ).exclude(id=game.id)[:4]

    context = {
        'game': game,
        'ulasan_list': ulasan_list,
        'games_serupa': games_serupa,
        'range_5': range(1, 6),
    }
    return render(request, 'store/detail_game.html', context)


def kategori_game(request, slug):
    kategori = get_object_or_404(Kategori, slug=slug)
    games = Game.objects.filter(kategori=kategori)
    kategori_list = Kategori.objects.all()

    context = {
        'kategori': kategori,
        'games': games,
        'kategori_list': kategori_list,
    }
    return render(request, 'store/kategori.html', context)


def cari_game(request):
    query = request.GET.get('q', '')
    games = []
    if query:
        games = Game.objects.filter(
            Q(nama__icontains=query) |
            Q(developer__icontains=query) |
            Q(deskripsi__icontains=query)
        )

    pencarian_populer = [
        'Mobile Legends', 'Free Fire', 'PUBG', 'Minecraft',
        'Genshin Impact', 'Among Us', 'Roblox', 'Clash of Clans',
    ]
    context = {
        'query': query,
        'games': games,
        'total': games.count() if query else 0,
        'pencarian_populer': pencarian_populer,
    }
    return render(request, 'store/cari.html', context)


def semua_game(request):
    kategori_slug = request.GET.get('kategori', '')
    urut = request.GET.get('urut', 'rating')
    games = Game.objects.all()
    kategori_list = Kategori.objects.all()
    kategori_aktif = None

    if kategori_slug:
        kategori_aktif = get_object_or_404(Kategori, slug=kategori_slug)
        games = games.filter(kategori=kategori_aktif)

    urut_map = {
        'rating': '-rating',
        'baru': '-tanggal_rilis',
        'nama': 'nama',
        'unduhan': '-total_unduhan',
    }
    games = games.order_by(urut_map.get(urut, '-rating'))

    context = {
        'games': games,
        'kategori_list': kategori_list,
        'kategori_aktif': kategori_aktif,
        'urut': urut,
    }
    return render(request, 'store/semua_game.html', context)
