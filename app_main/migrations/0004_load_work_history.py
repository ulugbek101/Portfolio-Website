"""Заменяет историю работы местами работы из резюме (ноябрь 2026)

Миграция одноразовая: удаляет все записи Job и создаёт их заново из WORK_HISTORY
"""

from datetime import date

from django.db import migrations

LANGUAGES = ("uz", "ru", "en")
DEFAULT_LANGUAGE = "uz"

TRAINING_SPECIALIST = {
    "uz": "O'qitish bo'yicha mutaxassis",
    "ru": "Специалист по обучению",
    "en": "Training Specialist",
}

# Места работы в порядке показа на сайте, обязанности: одна строка — один пункт списка
WORK_HISTORY = [
    {
        "company": "UNITEL LLC",
        "position": {
            "uz": "Korporativ ilovalarni ishlab chiqish bo'yicha yetakchi mutaxassis",
            "ru": "Ведущий специалист по разработке корпоративных приложений",
            "en": "Lead Enterprise Application Developer",
        },
        "responsibilities": {
            "uz": [
                "Beeline O'zbekiston xodimlari uchun biznes-jarayonlarni avtomatlashtirish korporativ "
                "platformasini ishlab chiqish va qo'llab-quvvatlash",
                "Django / Django REST Framework'da veb-ilovalarning server qismini loyihalash va ishlab chiqish",
                "Serverni boshqarish: loglarni kuzatish, servislarni systemctl orqali boshqarish",
                "Hujjatlarni ko'p bosqichli kelishish jarayonlarini ishlab chiqish va qo'llab-quvvatlash "
                "(HR buyruqlari, ishdan bo'shash arizalari, masofaviy ish, ruxsatnomalar va boshqalar)",
                "Elektron raqamli imzoni (ERI) hujjatlarni tasdiqlash jarayonlariga integratsiya qilish",
                "Email, SMS va push-kanallar orqali bildirishnomalar tizimini yaratish",
                "Rollar bo'yicha kirish huquqlarini sozlash va bo'limlar o'rtasida ma'lumotlarni himoyalash",
                "CI/CD jarayonlarini joriy etish va qo'llab-quvvatlash",
                "Xatolarni tuzatish, mavjud kodni refaktoring qilish va hujjatlashtirish",
                "Unit-testlar yozish",
                "Biznes-talablarni rasmiylashtirish va ularni arxitektura yechimlariga aylantirish",
            ],
            "ru": [
                "Разработка и поддержка корпоративной платформы автоматизации бизнес-процессов "
                "для сотрудников Beeline Узбекистан",
                "Проектирование и реализация серверной части веб-приложений на Django / Django REST Framework",
                "Администрирование сервера: мониторинг логов, управление сервисами через systemctl",
                "Разработка и поддержка многошаговых процессов согласования документов "
                "(HR-приказы, заявки на увольнение, дистанционная работа, пропуска и др.)",
                "Интеграция электронной цифровой подписи (ЭЦП) в процессы утверждения документов",
                "Реализация системы уведомлений через email, SMS и push-каналы",
                "Настройка ролевого разграничения доступа и защита данных между подразделениями",
                "Внедрение и поддержка CI/CD процессов",
                "Исправление багов, рефакторинг и документирование существующего кода",
                "Написание юнит-тестов",
                "Формализация бизнес-требований и их перевод в архитектурные решения",
            ],
            "en": [
                "Developing and maintaining a corporate business process automation platform "
                "for Beeline Uzbekistan employees",
                "Designing and building the server side of web applications with Django / Django REST Framework",
                "Server administration: log monitoring, managing services with systemctl",
                "Developing and maintaining multi-step document approval workflows "
                "(HR orders, resignation requests, remote work, access passes, etc.)",
                "Integrating electronic digital signatures (EDS) into document approval processes",
                "Building a notification system over email, SMS and push channels",
                "Setting up role-based access control and data isolation between departments",
                "Introducing and maintaining CI/CD pipelines",
                "Fixing bugs, refactoring and documenting existing code",
                "Writing unit tests",
                "Turning business requirements into formal specifications and architectural decisions",
            ],
        },
        "start_date": date(2025, 2, 1),
        "end_date": None,
        "is_current": True,
        "logo": "job-logos/resume/unitel.webp",
    },
    {
        "company": "NAJOT TA’LIM MARKAZI",
        "position": TRAINING_SPECIALIST,
        "responsibilities": {
            "uz": [
                "O'quv dasturi bo'yicha darslar o'tkazaman, murakkab mavzularni sodda va tushunarli tilda "
                "tushuntiraman hamda talabalarni o'qish jarayonida kuzatib boraman",
                "Amaliy topshiriqlar tayyorlayman, ishlarni tekshiraman va o'quvchilarning o'zlashtirishini "
                "nazorat qilaman",
                "Rag'batlantiruvchi va samarali o'quv muhitini yarataman, talabalarga ko'nikmalarini "
                "rivojlantirish va maqsadlariga erishishda yordam beraman",
                "O'quv materiallarini yangilash va o'qitish metodikasini takomillashtirishda ishtirok etaman",
            ],
            "ru": [
                "Провожу занятия по учебной программе, объясняю сложные темы простым и понятным языком "
                "и сопровождаю студентов в процессе обучения",
                "Готовлю практические задания, проверяю работы и контролирую прогресс учащихся",
                "Создаю мотивирующую и результативную учебную атмосферу, помогаю студентам развивать навыки "
                "и достигать поставленных целей",
                "Участвую в обновлении учебных материалов и улучшении методики преподавания",
            ],
            "en": [
                "Teaching classes to the curriculum, explaining complex topics in simple, clear language "
                "and guiding students through their studies",
                "Preparing practical assignments, reviewing students' work and tracking their progress",
                "Creating a motivating and productive learning environment, helping students build skills "
                "and reach their goals",
                "Helping update course materials and improve teaching methods",
            ],
        },
        "start_date": date(2025, 10, 1),
        "end_date": date(2026, 6, 30),
        "is_current": False,
        "logo": "job-logos/resume/najot-talim.webp",
    },
    {
        "company": "UBRAINS",
        "position": TRAINING_SPECIALIST,
        "responsibilities": {
            "uz": [
                "O'quv standartlariga rioya etilishini kuzatish",
                "Kurslarni rivojlantirishda ishtirok etish",
                "Yangi kurslarni ishlab chiqishda ishtirok etish",
            ],
            "ru": [
                "Слежение за соблюдением учебных стандартов",
                "Участие в развитии курсов",
                "Участие в разработке новых курсов",
            ],
            "en": [
                "Monitoring compliance with educational standards",
                "Contributing to course development",
                "Taking part in creating new courses",
            ],
        },
        "start_date": date(2023, 3, 1),
        "end_date": date(2026, 6, 30),
        "is_current": False,
        "logo": "job-logos/resume/ubrains.webp",
    },
    {
        "company": "HamkorBank",
        "position": {
            "uz": "Tizim administratori",
            "ru": "Системный администратор",
            "en": "System Administrator",
        },
        "responsibilities": {
            "uz": [
                "Xodimlar va tegishli departamentlarga kerakli kirish huquqlarini berish",
                "Tizimda yuzaga kelgan xatolar va nosozliklarni kuzatish hamda bartaraf etish",
                "Avtomatlashtirilgan to'lov tizimlarining to'g'ri ishlashini maxsus dastur orqali kuzatib borish "
                "va qo'llab-quvvatlash",
                "Ilovaning server qismini ishlab chiqish va unga xizmat ko'rsatish",
                "Server infratuzilmasini masshtablash",
                "Aniqlangan xatolarni tuzatish",
                "Dasturiy mahsulotning ishlash qobiliyati va unumdorligini muntazam kuzatib borish",
            ],
            "ru": [
                "Выдача нужного доступа персоналу и соответствующим департаментам",
                "Отслеживание и исправление возникших ошибок и осложнений в системе",
                "Сопровождение и отслеживание правильности работы автоматизированных платежных систем "
                "через специальную программу",
                "Разработка и обслуживание серверной части приложения",
                "Масштабирование серверной инфраструктуры",
                "Исправление выявленных багов",
                "Проведение регулярного мониторинга работоспособности и производительности программного продукта",
            ],
            "en": [
                "Granting the required access to staff and the relevant departments",
                "Tracking down and fixing errors and issues in the system",
                "Supporting and monitoring the correct operation of automated payment systems "
                "through dedicated software",
                "Developing and maintaining the server side of the application",
                "Scaling the server infrastructure",
                "Fixing reported bugs",
                "Regularly monitoring the software's availability and performance",
            ],
        },
        "start_date": date(2024, 12, 1),
        "end_date": date(2025, 1, 31),
        "is_current": False,
        "logo": "job-logos/resume/hamkorbank.webp",
    },
    {
        "company": "NAJOT TA’LIM MARKAZI",
        "position": TRAINING_SPECIALIST,
        "responsibilities": {
            "uz": [
                "Yangi kadrlarni o'qitish va tayyorlash",
                "Kurslarni ishlab chiqish va rivojlantirishda ishtirok etish",
                "Ichki loyihalarni ishlab chiqishda ishtirok etish",
                "Yangi o'quv rejasini tuzishda maslahat berish",
            ],
            "ru": [
                "Обучение и подготовка новых кадров",
                "Участие в разработке и в развитии курсов",
                "Участие в разработке внутренних проектов",
                "Консалтинг в составлении нового учебного плана",
            ],
            "en": [
                "Training and onboarding new staff",
                "Taking part in creating and improving courses",
                "Contributing to internal projects",
                "Consulting on a new curriculum",
            ],
        },
        "start_date": date(2024, 3, 1),
        "end_date": date(2024, 12, 31),
        "is_current": False,
        "logo": "job-logos/resume/najot-talim.webp",
    },
    {
        "company": "Moondiggy Dijital Ajans",
        "position": {
            "uz": "Python dasturchisi",
            "ru": "Программист Python",
            "en": "Python Developer",
        },
        "responsibilities": {
            "uz": [
                "Backendni ishlab chiqish va unga xizmat ko'rsatish",
                "So'rovlar va unumdorlikni optimallashtirish",
                "Testlash va sifatni ta'minlash",
                "Frontend bilan integratsiya",
                "Autentifikatsiya va xavfsizlik",
                "Uzluksiz integratsiya/uzluksiz yetkazib berish (CI/CD)",
            ],
            "ru": [
                "Разработка и обслуживание бэкенда",
                "Оптимизация запросов и производительности",
                "Тестирование и обеспечение качества",
                "Интеграция с фронтендом",
                "Аутентификация и безопасность",
                "Непрерывная интеграция/непрерывная доставка (CI/CD)",
            ],
            "en": [
                "Backend development and maintenance",
                "Query and performance optimization",
                "Testing and quality assurance",
                "Frontend integration",
                "Authentication and security",
                "Continuous integration/continuous delivery (CI/CD)",
            ],
        },
        "start_date": date(2022, 8, 1),
        "end_date": date(2023, 2, 28),
        "is_current": False,
        "logo": "",
    },
]


def translated_fields(field_name, values_by_language):
    """Раскладывает переводы по колонкам modeltranslation, базовая колонка берёт язык по умолчанию

    Пример: ("position", {"uz": "A", "ru": "B", "en": "C"})
    -> {"position": "A", "position_uz": "A", "position_ru": "B", "position_en": "C"}
    """
    fields = {field_name: values_by_language[DEFAULT_LANGUAGE]}
    for language in LANGUAGES:
        fields[f"{field_name}_{language}"] = values_by_language[language]
    return fields


def build_job_fields(job_data):
    """Собирает поля модели Job из записи WORK_HISTORY

    Пример: запись UNITEL -> {"company_ru": "UNITEL LLC", "position_ru": "Ведущий специалист…",
    "responsibilities_ru": "Разработка…\\nПроектирование…", "start_date": date(2025, 2, 1), ...}
    """
    company_by_language = {}
    responsibilities_by_language = {}
    for language in LANGUAGES:
        company_by_language[language] = job_data["company"]
        lines = job_data["responsibilities"][language]
        responsibilities_by_language[language] = "\n".join(lines)

    fields = {
        "start_date": job_data["start_date"],
        "end_date": job_data["end_date"],
        "is_current": job_data["is_current"],
        "logo": job_data["logo"],
    }
    fields.update(translated_fields("company", company_by_language))
    fields.update(translated_fields("position", job_data["position"]))
    fields.update(translated_fields("responsibilities", responsibilities_by_language))
    return fields


def load_work_history(apps, schema_editor):
    """Удаляет всю текущую историю работы и записывает места работы из резюме

    Пример: 3 старые записи в БД -> 6 записей из WORK_HISTORY с order 0..5
    """
    Job = apps.get_model("app_main", "Job")
    Job.objects.all().delete()
    for order, job_data in enumerate(WORK_HISTORY):
        Job.objects.create(order=order, **build_job_fields(job_data))


class Migration(migrations.Migration):
    """Одноразовая замена истории работы данными из резюме, откат ничего не восстанавливает"""

    dependencies = [
        ("app_main", "0003_job_position"),
    ]

    operations = [
        migrations.RunPython(load_work_history, migrations.RunPython.noop),
    ]
