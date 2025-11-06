from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from blog.models import Category, Post, Comment
from datetime import timedelta

class Command(BaseCommand):
    help = 'Wypełnia bazę danych przykładowymi danymi'

    def handle(self, *args, **kwargs):
        # Utwórz superusera jeśli nie istnieje
        if not User.objects.filter(username='admin').exists():
            admin = User.objects.create_superuser(
                username='admin',
                email='admin@cyberedukator.pl',
                password='admin123'
            )
            self.stdout.write(self.style.SUCCESS('✅ Utworzono superusera: admin / admin123'))
        else:
            admin = User.objects.get(username='admin')
            self.stdout.write(self.style.SUCCESS('✅ Superuser już istnieje'))

        # Utwórz kategorie
        categories_data = [
            {'name': 'Phishing', 'icon': '🎣', 'description': 'Artykuły o atakach phishingowych'},
            {'name': 'Malware', 'icon': '🦠', 'description': 'Wszystko o złośliwym oprogramowaniu'},
            {'name': 'Hasła', 'icon': '🔐', 'description': 'Bezpieczne zarządzanie hasłami'},
            {'name': 'Bezpieczeństwo sieci', 'icon': '🌐', 'description': 'Ochrona sieci i połączeń'},
            {'name': 'Prywatność', 'icon': '🕵️', 'description': 'Ochrona danych osobowych'},
            {'name': 'Szyfrowanie', 'icon': '🔒', 'description': 'Technologie szyfrowania'},
        ]

        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={
                    'icon': cat_data['icon'],
                    'description': cat_data['description']
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'✅ Utworzono kategorię: {category.name}'))

        # Utwórz przykładowe posty
        posts_data = [
            {
                'title': 'Jak tworzyć bezpieczne hasła w 2025?',
                'category': 'Hasła',
                'icon': '🔐',
                'excerpt': 'Poznaj najnowsze metody tworzenia i zarządzania hasłami, które ochronią Twoje konta przed włamaniami.',
                'content': '''Bezpieczne hasła to podstawa cyberbezpieczeństwa. W 2025 roku zaleca się:

1. Używanie haseł o długości minimum 16 znaków
2. Kombinacja wielkich i małych liter, cyfr i znaków specjalnych
3. Unikalne hasła dla każdego konta
4. Korzystanie z menedżerów haseł

Polecane menedżery haseł:
- Bitwarden (open source, darmowy)
- 1Password (zaawansowane funkcje)
- KeePass (offline, maksymalna kontrola)

Pamiętaj również o włączeniu dwuskładnikowego uwierzytelniania (2FA) wszędzie gdzie to możliwe!''',
                'views': 245
            },
            {
                'title': 'Rozpoznaj atak phishingowy zanim będzie za późno',
                'category': 'Phishing',
                'icon': '🎣',
                'excerpt': 'Ataki phishingowe stają się coraz bardziej wyrafinowane. Naucz się rozpoznawać podejrzane wiadomości.',
                'content': '''Phishing to jedna z najpopularniejszych metod ataków w sieci. Czerwone flagi:

1. Podejrzany adres nadawcy (sprawdź dokładnie domenę)
2. Presja czasowa ("konto zostanie zablokowane za 24h")
3. Prośby o dane osobowe lub hasła
4. Błędy językowe lub nienaturalne sformułowania
5. Podejrzane linki (najedź myszką przed kliknięciem)

W 2025 roku atakujący używają AI do tworzenia spersonalizowanych wiadomości. Bądź czujny!

Jak się chronić:
- Zawsze sprawdzaj URL przed logowaniem
- Nie klikaj w linki w emailach
- Używaj menedżera haseł
- Włącz 2FA''',
                'views': 387
            },
            {
                'title': 'Rodzaje malware: Kompletny przewodnik',
                'category': 'Malware',
                'icon': '🦠',
                'excerpt': 'Wirusy, trojany, ransomware, spyware - poznaj wszystkie rodzaje złośliwego oprogramowania.',
                'content': '''Malware to złośliwe oprogramowanie zaprojektowane do uszkodzenia lub nieautoryzowanego dostępu do systemów.

Główne typy malware:

1. Wirusy - replikują się przez infekcję plików
2. Trojany - ukrywają się jako legalne oprogramowanie
3. Ransomware - szyfruje pliki i żąda okupu
4. Spyware - szpieguje użytkownika
5. Adware - wyświetla niechciane reklamy
6. Rootkity - ukrywają obecność innych programów
7. Cryptojacking - wykorzystuje moc obliczeniową do kopania kryptowalut

Jak się chronić:
- Aktualizuj system operacyjny
- Używaj antywirusa
- Nie pobieraj z nieznanych źródeł
- Regularnie twórz backupy
- Używaj firewalla''',
                'views': 512
            },
            {
                'title': 'Szyfrowanie end-to-end: Dlaczego jest ważne?',
                'category': 'Szyfrowanie',
                'icon': '🔒',
                'excerpt': 'Zrozum, jak działa szyfrowanie end-to-end i dlaczego powinno być standardem.',
                'content': '''Szyfrowanie end-to-end (E2EE) zapewnia, że tylko nadawca i odbiorca mogą odczytać wiadomość.

Jak działa E2EE:
1. Wiadomość jest szyfrowana na urządzeniu nadawcy
2. Przesyłana w postaci zaszyfrowanej
3. Deszyfrowana dopiero na urządzeniu odbiorcy

Aplikacje z E2EE:
- Signal
- WhatsApp
- Telegram (czaty sekretne)
- iMessage

Pamiętaj: Nawet dostawca usługi nie może odczytać Twoich wiadomości!''',
                'views': 298
            },
            {
                'title': 'VPN: Czy naprawdę jesteś anonimowy?',
                'category': 'Bezpieczeństwo sieci',
                'icon': '🌐',
                'excerpt': 'Prawda o VPN-ach, które obiecują całkowitą anonimowość.',
                'content': '''VPN (Virtual Private Network) szyfruje połączenie internetowe i maskuje IP.

Co VPN MOŻE:
- Ukryć adres IP przed odwiedzanymi stronami
- Zaszyfrować połączenie w publicznym WiFi
- Ominąć blokady geograficzne

Czego VPN NIE MOŻE:
- Zapewnić całkowitej anonimowości
- Chronić przed malware
- Ukryć aktywności przed dostawcą VPN

Wybierz VPN z polityką no-logs i opartą w kraju z dobrymi prawami prywatności.''',
                'views': 421
            },
            {
                'title': 'Ochrona prywatności w mediach społecznościowych',
                'category': 'Prywatność',
                'icon': '🕵️',
                'excerpt': 'Praktyczny przewodnik po ustawieniach prywatności w social media.',
                'content': '''Media społecznościowe zbierają ogromne ilości danych. Jak się chronić:

Facebook/Instagram:
- Ogranicz widoczność postów do znajomych
- Wyłącz śledzenie aktywności
- Usuń połączone aplikacje
- Wyłącz rozpoznawanie twarzy

Twitter/X:
- Chroń tweety
- Wyłącz udostępnianie lokalizacji
- Ogranicz personalizację reklam

LinkedIn:
- Kontroluj, kto może widzieć Twoje połączenia
- Wyłącz aktywność online
- Ogranicz dane w profilu publicznym

Pamiętaj: Co raz opublikujesz w internecie, zostaje tam na zawsze!''',
                'views': 356
            }
        ]

        for post_data in posts_data:
            category = Category.objects.get(name=post_data['category'])
            post, created = Post.objects.get_or_create(
                title=post_data['title'],
                defaults={
                    'author': admin,
                    'category': category,
                    'icon': post_data['icon'],
                    'excerpt': post_data['excerpt'],
                    'content': post_data['content'],
                    'status': 'published',
                    'published_at': timezone.now() - timedelta(days=posts_data.index(post_data)),
                    'views': post_data['views']
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'✅ Utworzono post: {post.title}'))

        # Utwórz przykładowe komentarze
        posts = Post.objects.all()[:3]
        comments_data = [
            {'name': 'Jan Kowalski', 'email': 'jan@example.com', 'text': 'Świetny artykuł! Bardzo pomocny.'},
            {'name': 'Anna Nowak', 'email': 'anna@example.com', 'text': 'Dziękuję za praktyczne wskazówki.'},
            {'name': 'Piotr Wiśniewski', 'email': 'piotr@example.com', 'text': 'Czy możecie napisać więcej na ten temat?'},
        ]

        for post in posts:
            for comment_data in comments_data:
                comment, created = Comment.objects.get_or_create(
                    post=post,
                    name=comment_data['name'],
                    email=comment_data['email'],
                    defaults={
                        'body': comment_data['text'],
                        'approved': True
                    }
                )

        self.stdout.write(self.style.SUCCESS('\n🎉 Baza danych została wypełniona przykładowymi danymi!'))
        self.stdout.write(self.style.SUCCESS('📊 Statystyki:'))
        self.stdout.write(self.style.SUCCESS(f'   - Kategorie: {Category.objects.count()}'))
        self.stdout.write(self.style.SUCCESS(f'   - Posty: {Post.objects.count()}'))
        self.stdout.write(self.style.SUCCESS(f'   - Komentarze: {Comment.objects.count()}'))
        self.stdout.write(self.style.SUCCESS('\n🔐 Login: admin'))
        self.stdout.write(self.style.SUCCESS('🔑 Hasło: admin123'))
