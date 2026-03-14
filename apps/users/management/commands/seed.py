from django.core.management.base import BaseCommand
from datetime import date, timedelta


class Command(BaseCommand):
    help = "Test ma'lumotlar yaratish"

    def handle(self, *args, **kwargs):
        from apps.users.models import User
        from apps.projects.models import Project

        self.stdout.write('\n⚡ Test ma\'lumotlar yuklanmoqda...\n')

        users_data = [
            dict(username='client1',     email='client1@example.com',     phone='+998901111111', role='client',
                 bio='Veb loyihalar bilan shug\'ullanaman.', password='client123'),
            dict(username='client2',     email='client2@example.com',     phone='+998902222222', role='client',
                 bio='IT kompaniyasi rahbari.', password='client123'),
            dict(username='freelancer1', email='freelancer1@example.com', phone='+998903333333', role='freelancer',
                 bio='5 yillik tajribaga ega full-stack developer. Django, React, PostgreSQL.', password='freelancer123'),
            dict(username='freelancer2', email='freelancer2@example.com', phone='+998904444444', role='freelancer',
                 bio='UI/UX dizayner va frontend developer. Figma, React, Tailwind.', password='freelancer123'),
            dict(username='freelancer3', email='freelancer3@example.com', phone='+998905555555', role='freelancer',
                 bio='Mobile app developer. Flutter va React Native.', password='freelancer123'),
        ]

        created = {}
        for d in users_data:
            u, new = User.objects.get_or_create(username=d['username'], defaults={
                'email': d['email'], 'phone': d['phone'],
                'role': d['role'], 'bio': d['bio'], 'is_active': True,
            })
            if new:
                u.set_password(d['password'])
                u.save()
                self.stdout.write(f"  ✅ {u.username} ({u.role})")
            else:
                self.stdout.write(f"  ⏭  {u.username} (mavjud)")
            created[d['username']] = u

        projects_data = [
            dict(title='E-commerce sayt yaratish',
                 description='Kiyim-kechak sotuvi uchun to\'liq e-commerce platform. Django backend, React frontend. Payme/Click integratsiyasi, admin panel.',
                 budget=2500, days=30, client='client1'),
            dict(title='Mobile ilova dizayni (UI/UX)',
                 description='Oziq-ovqat yetkazib berish ilovasi dizayni. Figma prototip, dizayn tizimi, iOS va Android komponentlar.',
                 budget=800, days=15, client='client1'),
            dict(title='Django REST API ishlab chiqish',
                 description='Microservices arxitekturasi asosida REST API. JWT autentifikatsiya, Swagger, PostgreSQL, Redis.',
                 budget=1800, days=25, client='client2'),
            dict(title='Landing page yaratish',
                 description='Zamonaviy animatsiyali landing page. HTML/CSS/JS, responsive dizayn, SEO optimizatsiya.',
                 budget=350, days=10, client='client2'),
            dict(title='Flutter mobil ilovasi',
                 description='Fintech startup uchun Flutter ilovasi. Bank kartasi bog\'lash, pul o\'tkazma, qoldiq ko\'rish.',
                 budget=3500, days=45, client='client1'),
        ]

        for d in projects_data:
            p, new = Project.objects.get_or_create(title=d['title'], defaults={
                'description': d['description'],
                'budget': d['budget'],
                'deadline': date.today() + timedelta(days=d['days']),
                'client': created[d['client']],
                'status': 'open',
            })
            if new:
                self.stdout.write(f"  ✅ Loyiha: {p.title[:45]}")

        self.stdout.write(self.style.SUCCESS('\n🎉 Tayyor!\n'))
        self.stdout.write('━' * 50)
        self.stdout.write('\n🔑 LOGIN:')
        self.stdout.write('  client1      / client123')
        self.stdout.write('  client2      / client123')
        self.stdout.write('  freelancer1  / freelancer123')
        self.stdout.write('  freelancer2  / freelancer123')
        self.stdout.write('  freelancer3  / freelancer123')
        self.stdout.write('\n🌐 http://127.0.0.1:8000/')
        self.stdout.write('━' * 50 + '\n')
