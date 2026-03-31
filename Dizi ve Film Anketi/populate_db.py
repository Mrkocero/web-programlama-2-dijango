import os
import django
from django.utils import timezone

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'anket_sistemi.settings')
django.setup()

from django.contrib.auth.models import User
from anketler.models import Poll, Question, Choice

# Create superuser
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin')

# Create Poll 1
p1 = Poll.objects.create(title="Tüm Zamanların En İyi Filmleri", pub_date=timezone.now())

q1 = Question.objects.create(poll=p1, question_text="En iyi bilim kurgu filmi hangisidir?")
Choice.objects.create(question=q1, choice_text="Yıldızlararası (Interstellar)", votes=0)
Choice.objects.create(question=q1, choice_text="Matrix (The Matrix)", votes=0)
Choice.objects.create(question=q1, choice_text="Başlangıç (Inception)", votes=0)

q2 = Question.objects.create(poll=p1, question_text="En iyi seri katil temalı film hangisidir?")
Choice.objects.create(question=q2, choice_text="Kuzuların Sessizliği", votes=0)
Choice.objects.create(question=q2, choice_text="Yedi (Se7en)", votes=0)
Choice.objects.create(question=q2, choice_text="Zodyak (Zodiac)", votes=0)

# Create Poll 2
p2 = Poll.objects.create(title="Efsanevi Diziler", pub_date=timezone.now())

q3 = Question.objects.create(poll=p2, question_text="En iyi komedi dizisi hangisi?")
Choice.objects.create(question=q3, choice_text="The Office", votes=0)
Choice.objects.create(question=q3, choice_text="Friends", votes=0)
Choice.objects.create(question=q3, choice_text="Brooklyn Nine-Nine", votes=0)
Choice.objects.create(question=q3, choice_text="How I Met Your Mother", votes=0)

q4 = Question.objects.create(poll=p2, question_text="En iyi fantastik kurgu / macera dizisi hangisi?")
Choice.objects.create(question=q4, choice_text="Game of Thrones", votes=0)
Choice.objects.create(question=q4, choice_text="Yüzüklerin Efendisi: Güç Yüzükleri", votes=0)
Choice.objects.create(question=q4, choice_text="The Witcher", votes=0)

print("Database populated successfully.")
