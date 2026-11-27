from django.test import TestCase
from django.urls import NoReverseMatch, reverse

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
