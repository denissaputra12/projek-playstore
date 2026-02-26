#!/bin/bash
echo "🎮 Setup GameStore..."

echo "📦 Membuat migrasi..."
uv run python manage.py makemigrations

echo "🗄️ Menjalankan migrasi database..."
uv run python manage.py migrate

echo "📂 Mengumpulkan static files..."
uv run python manage.py collectstatic --noinput 2>/dev/null || true

echo "📥 Loading data awal..."
uv run python manage.py loaddata store/fixtures/data_awal.json

echo "👤 Membuat superuser (admin/admin123)..."
uv run python manage.py shell -c "
from django.contrib.auth.models import User
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@gamestore.id', 'admin123')
    print('Superuser admin dibuat!')
else:
    print('Superuser sudah ada.')
"

echo ""
echo "✅ Setup selesai!"
echo "🚀 Jalankan: bash run.sh"
echo "🌐 URL: http://127.0.0.1:8000"
echo "🔐 Admin: http://127.0.0.1:8000/admin (admin/admin123)"
