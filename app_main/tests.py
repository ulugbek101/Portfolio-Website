from datetime import date
from unittest import mock

from django.test import TestCase
from django.urls import NoReverseMatch, reverse
from django.utils import translation

from .models import Job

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
