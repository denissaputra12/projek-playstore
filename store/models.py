from django.db import models
from django.utils.text import slugify


class Kategori(models.Model):
    nama = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    ikon = models.CharField(max_length=50, default='🎮')
    warna = models.CharField(max_length=20, default='#6c63ff')

    class Meta:
        verbose_name = 'Kategori'
        verbose_name_plural = 'Kategori'
        ordering = ['nama']

    def __str__(self):
        return self.nama

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nama)
        super().save(*args, **kwargs)


class Game(models.Model):
    RATING_CHOICES = [
        ('semua_umur', 'Semua Umur'),
        ('3+', '3+'),
        ('7+', '7+'),
        ('12+', '12+'),
        ('16+', '16+'),
        ('18+', '18+'),
    ]

    nama = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    developer = models.CharField(max_length=150)
    kategori = models.ForeignKey(Kategori, on_delete=models.SET_NULL, null=True, related_name='games')
    deskripsi = models.TextField()
    versi = models.CharField(max_length=20, default='1.0.0')
    ukuran = models.CharField(max_length=20, default='50 MB')
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=4.0)
    total_ulasan = models.PositiveIntegerField(default=0)
    total_unduhan = models.CharField(max_length=30, default='1Jt+')
    batas_usia = models.CharField(max_length=15, choices=RATING_CHOICES, default='semua_umur')
    harga = models.DecimalField(max_digits=10, decimal_places=0, default=0)
    gambar = models.ImageField(upload_to='games/', blank=True, null=True)
    warna_tema = models.CharField(max_length=20, default='#6c63ff')
    warna_sekunder = models.CharField(max_length=20, default='#ff6584')
    unggulan = models.BooleanField(default=False)
    baru = models.BooleanField(default=False)
    tanggal_rilis = models.DateField(auto_now_add=True)
    diperbarui = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Game'
        verbose_name_plural = 'Games'
        ordering = ['-unggulan', '-rating']

    def __str__(self):
        return self.nama

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nama)
        super().save(*args, **kwargs)

    @property
    def harga_display(self):
        if self.harga == 0:
            return 'Gratis'
        return f'Rp {self.harga:,.0f}'

    @property
    def bintang_penuh(self):
        return int(self.rating)

    @property
    def punya_setengah_bintang(self):
        return (self.rating - int(self.rating)) >= 0.5


class Screenshot(models.Model):
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='screenshots')
    gambar = models.ImageField(upload_to='screenshots/')
    keterangan = models.CharField(max_length=200, blank=True)
    urutan = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['urutan']

    def __str__(self):
        return f'{self.game.nama} - Screenshot {self.urutan}'


class Ulasan(models.Model):
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='ulasan')
    nama_pengguna = models.CharField(max_length=100)
    avatar_inisial = models.CharField(max_length=2, default='U')
    warna_avatar = models.CharField(max_length=20, default='#6c63ff')
    bintang = models.PositiveSmallIntegerField(default=5)
    komentar = models.TextField()
    tanggal = models.DateField(auto_now_add=True)
    suka = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = 'Ulasan'
        verbose_name_plural = 'Ulasan'
        ordering = ['-tanggal']

    def __str__(self):
        return f'{self.nama_pengguna} - {self.game.nama}'
