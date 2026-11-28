import random
from datacenter.models import Schoolkid, Mark, Chastisement, Lesson, Commendation


COMMENDATIONS = [
    'Молодец!', 'Отлично!', 'Хорошо!', 'Гораздо лучше, чем я ожидал!',
    'Ты меня приятно удивил!', 'Великолепно!', 'Прекрасно!',
    'Ты меня очень обрадовал!', 'Именно этого я давно ждал от тебя!',
    'Сказано здорово – просто и ясно!', 'Ты, как всегда, точен!',
    'Очень хороший ответ!', 'Талантливо!', 'Ты сегодня прыгнул выше головы!',
    'Я поражен!', 'Уже существенно лучше!', 'Потрясающе!', 'Замечательно!',
    'Прекрасное начало!', 'Так держать!', 'Ты на верном пути!', 'Здорово!',
    'Это как раз то, что нужно!', 'Я тобой горжусь!',
    'С каждым разом у тебя получается всё лучше!',
    'Мы с тобой не зря поработали!', 'Я вижу, как ты стараешься!',
    'Ты растешь над собой!', 'Ты многое сделал, я это вижу!',
    'Теперь у тебя точно все получится!',
]


def get_schoolkid(name):
    try:
        return Schoolkid.objects.get(full_name__contains=name)
    except Schoolkid.MultipleObjectsReturned:
        print(f'Найдено несколько учеников с именем "{name}". Уточните запрос.')
    except Schoolkid.DoesNotExist:
        print(f'Ученик с именем "{name}" не найден.')


def fix_marks(name):
    schoolkid = get_schoolkid(name)
    if not schoolkid:
        return
    Mark.objects.filter(schoolkid=schoolkid, points__lte=3).update(points=5)


def remove_chastisements(name):
    schoolkid = get_schoolkid(name)
    if not schoolkid:
        return
    Chastisement.objects.filter(schoolkid=schoolkid).delete()


def create_commendation(name, subject):
    schoolkid = get_schoolkid(name)
    if not schoolkid:
        return
    lesson = Lesson.objects.filter(
        year_of_study=schoolkid.year_of_study,
        group_letter=schoolkid.group_letter,
        subject__title=subject,
    ).order_by('-date').first()
    if not lesson:
        print(f'Урок по предмету "{subject}" не найден.')
        return
    Commendation.objects.create(
        text=random.choice(COMMENDATIONS),
        created=lesson.date,
        schoolkid=schoolkid,
        subject=lesson.subject,
        teacher=lesson.teacher,
    )