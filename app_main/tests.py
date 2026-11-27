from datetime import date
from pathlib import Path
from unittest import mock

from django.conf import settings
from django.db import connection
from django.db.migrations.loader import MigrationLoader
from django.test import TestCase
from django.urls import NoReverseMatch, reverse
from django.utils import translation

from .models import Job

# Места работы из резюме в порядке показа: (компания, должность ru, начало, конец, работает сейчас)
RESUME_JOBS = [
    ("UNITEL LLC", "Ведущий специалист по разработке корпоративных приложений", date(2025, 2, 1), None, True),
    ("NAJOT TA’LIM MARKAZI", "Специалист по обучению", date(2025, 10, 1), date(2026, 6, 30), False),
    ("UBRAINS", "Специалист по обучению", date(2023, 3, 1), date(2026, 6, 30), False),
    ("HamkorBank", "Системный администратор", date(2024, 12, 1), date(2025, 1, 31), False),
    ("NAJOT TA’LIM MARKAZI", "Специалист по обучению", date(2024, 3, 1), date(2024, 12, 31), False),
    ("Moondiggy Dijital Ajans", "Программист Python", date(2022, 8, 1), date(2023, 2, 28), False),
]

# Имена файлов логотипов без расширения в том же порядке, пустая строка — без логотипа
RESUME_LOGO_STEMS = ["unitel", "najot-talim", "ubrains", "hamkorbank", "najot-talim", ""]

CHALLENGE_URLS = (
    "/twelve-day-challenge/",
    "/twelve-day-challenge/uz/",
    "/twelve-day-challenge/callback/",
)


class ChallengeRemovedTests(TestCase):
    """Проверяет, что двенадцатидневный челлендж полностью удалён с сайта"""

    def test_challenge_pages_return_404(self):
        """Бывшие страницы челленджа отвечают 404, например /twelve-day-challenge/uz/ -> 404"""
        for url in CHALLENGE_URLS:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 404)

    def test_sitemap_has_no_challenge(self):
        """В sitemap.xml нет ни одной ссылки на /twelve-day-challenge/"""
        response = self.client.get("/sitemap.xml")
        self.assertNotContains(response, "twelve-day-challenge")

    def test_challenge_url_names_removed(self):
        """Имена маршрутов челленджа больше не резолвятся: reverse(name) -> NoReverseMatch"""
        url_names = ("twelve_day_challenge", "twelve_day_challenge_uz", "challenge_callback")
        for url_name in url_names:
            with self.subTest(url_name=url_name):
                with self.assertRaises(NoReverseMatch):
                    reverse(url_name)


class JobDurationTests(TestCase):
    """Проверяет подсчёт стажа по календарным месяцам включительно, как в hh.ru"""

    def test_finished_job_counts_both_edge_months(self):
        """Март 2024 — декабрь 2024 -> «10 months»"""
        job = Job(start_date=date(2024, 3, 1), end_date=date(2024, 12, 31))
        with translation.override("en"):
            self.assertEqual(job.duration, "10 months")

    def test_single_month_job(self):
        """Декабрь 2024 — декабрь 2024 -> «1 month», а не «Less than a month»"""
        job = Job(start_date=date(2024, 12, 1), end_date=date(2024, 12, 31))
        with translation.override("en"):
            self.assertEqual(job.duration, "1 month")

    def test_current_job_counts_current_month(self):
        """Февраль 2025 — по сей день при сегодняшней дате 27.11.2026 -> «1 year 10 months»"""
        job = Job(start_date=date(2025, 2, 1), is_current=True)
        today = date(2026, 11, 27)
        with mock.patch("app_main.models.timezone.localdate", return_value=today):
            with translation.override("en"):
                self.assertEqual(job.duration, "1 year 10 months")

    def test_future_start_shows_less_than_a_month(self):
        """Начало в будущем (01.12.2026 при сегодня 27.11.2026) -> «Less than a month» без падения"""
        job = Job(start_date=date(2026, 12, 1), is_current=True)
        today = date(2026, 11, 27)
        with mock.patch("app_main.models.timezone.localdate", return_value=today):
            with translation.override("en"):
                self.assertEqual(job.duration, "Less than a month")


class JobPositionTests(TestCase):
    """Проверяет, что должность выводится на странице истории работы"""

    def test_work_history_page_shows_position(self):
        """У работы должность «Backend-разработчик» -> она есть на странице /work/"""
        job = Job(company="Acme", responsibilities="Код", start_date=date(2024, 1, 1))
        job.position = "Backend-разработчик"
        job.save()

        response = self.client.get(reverse("work_history"))

        self.assertContains(response, "Backend-разработчик")


class ResumeWorkHistoryTests(TestCase):
    """Проверяет историю работы, которую записывает миграция из резюме"""

    def test_jobs_match_resume(self):
        """Компании, должности и даты как в резюме, в его порядке и без лишних мест работы"""
        jobs = Job.objects.values_list("company_ru", "position_ru", "start_date", "end_date", "is_current")
        self.assertEqual(list(jobs), RESUME_JOBS)

    def test_company_name_is_same_in_every_language(self):
        """Название компании одинаково на uz/ru/en: «UNITEL LLC» -> «UNITEL LLC» везде"""
        names = list(Job.objects.values_list("company_uz", "company_ru", "company_en"))
        self.assertEqual(len(names), len(RESUME_JOBS))
        for uz_name, ru_name, en_name in names:
            with self.subTest(company=ru_name):
                self.assertEqual(uz_name, ru_name)
                self.assertEqual(en_name, ru_name)

    def test_every_language_is_filled(self):
        """Должность и обязанности есть на uz/ru/en, а пунктов обязанностей столько же, сколько в ru"""
        jobs = list(Job.objects.all())
        self.assertEqual(len(jobs), len(RESUME_JOBS))
        for job in jobs:
            ru_line_count = len(job.responsibilities_ru.splitlines())
            for language in ("uz", "ru", "en"):
                with self.subTest(company=job.company_ru, language=language):
                    responsibilities = getattr(job, f"responsibilities_{language}")
                    self.assertTrue(getattr(job, f"position_{language}"))
                    self.assertEqual(len(responsibilities.splitlines()), ru_line_count)

    def test_logos_match_companies(self):
        """Логотип привязан к своей компании: UNITEL -> unitel, у Moondiggy логотипа нет"""
        logo_stems = []
        for job in Job.objects.all():
            stem = ""
            if job.logo:
                stem = Path(job.logo.name).stem
            logo_stems.append(stem)
        self.assertEqual(logo_stems, RESUME_LOGO_STEMS)

    def test_logo_files_are_shipped(self):
        """Каждый логотип лежит в репозитории: media/job-logos/resume/unitel.webp существует"""
        jobs_with_logo = [job for job in Job.objects.all() if job.logo]
        self.assertEqual(len(jobs_with_logo), 5)
        for job in jobs_with_logo:
            with self.subTest(logo=job.logo.name):
                logo_path = Path(settings.MEDIA_ROOT) / job.logo.name
                self.assertTrue(logo_path.is_file())

    def test_russian_page_shows_resume_position(self):
        """На /ru/work/ видны компания и должность из резюме"""
        # LocaleMiddleware оставит ru включённым после запроса: сбрасываем, чтобы не задеть другие тесты
        self.addCleanup(translation.deactivate)
        with translation.override("ru"):
            url = reverse("work_history")
        response = self.client.get(url)
        self.assertContains(response, "UNITEL LLC")
        self.assertContains(response, "Ведущий специалист по разработке корпоративных приложений")

    def test_migration_replaces_existing_jobs(self):
        """Миграция стирает прежнюю историю: старая запись + миграция -> только 6 записей из резюме"""
        loader = MigrationLoader(connection)
        migration_keys = []
        for app_label, migration_name in loader.disk_migrations:
            if app_label == "app_main" and migration_name.endswith("_load_work_history"):
                migration_keys.append((app_label, migration_name))
        self.assertEqual(len(migration_keys), 1, "Не найдена миграция app_main/*_load_work_history")

        migration_key = migration_keys[0]
        historical_apps = loader.project_state(migration_key, at_end=False).apps
        load_work_history = loader.disk_migrations[migration_key].operations[0].code
        old_job = Job.objects.create(company="Old company", responsibilities="Old", start_date=date(2020, 1, 1))

        load_work_history(historical_apps, None)

        self.assertFalse(Job.objects.filter(pk=old_job.pk).exists())
        self.assertEqual(Job.objects.count(), len(RESUME_JOBS))
