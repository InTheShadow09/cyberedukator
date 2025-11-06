from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from blog.models import Category, Post


class Command(BaseCommand):
    help = 'Populuje bazę danych przykładowymi danymi'

    def handle(self, *args, **kwargs):
        # Utwórz użytkownika jeśli nie istnieje
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@cyberedukator.pl', 'admin123')
            self.stdout.write(self.style.SUCCESS('Utworzono superusera: admin/admin123'))

        # Kategorie
        categories_data = [
            {'name': 'Phishing', 'icon': '🎣'},
            {'name': 'Malware', 'icon': '🦠'},
            {'name': 'Hasła', 'icon': '🔐'},
            {'name': 'Bezpieczeństwo sieci', 'icon': '🌐'},
            {'name': 'Prywatność', 'icon': '🕵️'},
            {'name': 'Szyfrowanie', 'icon': '🔒'},
        ]

        for cat_data in categories_data:
            Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={'icon': cat_data['icon']}
            )

        self.stdout.write(self.style.SUCCESS('Utworzono kategorie'))

        # Przykładowe posty
        admin = User.objects.get(username='admin')
        posts_data = [
            {
                'title': 'Jak tworzyć bezpieczne hasła w 2025?',
                'category': 'Hasła',
                'icon': '🔐',
                'excerpt': 'Poznaj najnowsze metody tworzenia i zarządzania hasłami, które ochronią Twoje konta przed włamaniami.',
                'content': 'Treść artykułu o hasłach...'
            },
            {
                'title': 'Rozpoznaj atak phishingowy zanim będzie za późno',
                'category': 'Phishing',
                'icon': '🎣',
                'excerpt': 'Ataki phishingowe stają się coraz bardziej wyrafinowane. Naucz się rozpoznawać podejrzane wiadomości.',
                'content': 'Treść artykułu o phishingu...'
            },
        ]

        for post_data in posts_data:
            category = Category.objects.get(name=post_data['category'])
            Post.objects.get_or_create(
                title=post_data['title'],
                defaults={
                    'author': admin,
                    'category': category,
                    'icon': post_data['icon'],
                    'excerpt': post_data['excerpt'],
                    'content': post_data['content'],
                    'status': 'published',
                    'published_at': timezone.now(),
                }
            )

        self.stdout.write(self.style.SUCCESS('✅ Blog został wypełniony przykładowymi danymi!'))
