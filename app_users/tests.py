from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

User = get_user_model()

PASSWORD = "Sup3r-Secret-Pass!"
REGISTRATION_DATA = {
    "username": "newuser",
    "email": "newuser@example.com",
    "password1": PASSWORD,
    "password2": PASSWORD,
}


class RegistrationTests(TestCase):
    """Проверяет регистрацию нового пользователя"""

    def setUp(self):
        """Ошибка во view приходит ответом 500, как у пользователя, а не исключением в тесте"""
        self.client.raise_request_exception = False

    def test_registration_logs_user_in_and_redirects_home(self):
        """Валидная форма -> редирект на главную (302), и новый пользователь сразу вошёл"""
        response = self.client.post(reverse("register"), REGISTRATION_DATA)

        self.assertRedirects(response, reverse("index"), fetch_redirect_response=False)
        new_user = User.objects.get(username="newuser")
        self.assertEqual(self.client.session.get("_auth_user_id"), str(new_user.pk))


class SafeNextRedirectTests(TestCase):
    """Проверяет, что next после входа и регистрации ведёт только на этот же сайт"""

    def test_registration_redirects_only_to_local_next(self):
        """Регистрация: next=https://evil.example -> на главную, next=/posts/ -> на /posts/"""
        cases = [
            ("user1", "https://evil.example/phish", reverse("index")),
            ("user2", "/posts/", "/posts/"),
        ]
        for username, next_url, expected_url in cases:
            with self.subTest(next=next_url):
                self.client.logout()
                form_data = dict(REGISTRATION_DATA, username=username, email=f"{username}@example.com")
                form_data["next"] = next_url

                response = self.client.post(reverse("register"), form_data)

                self.assertRedirects(response, expected_url, fetch_redirect_response=False)

    def test_login_redirects_only_to_local_next(self):
        """Вход: next=//evil.example -> на главную, next=/posts/ -> на /posts/"""
        User.objects.create_user(username="olduser", email="old@example.com", password=PASSWORD)
        cases = [
            ("//evil.example", reverse("index")),
            ("/posts/", "/posts/"),
        ]
        for next_url, expected_url in cases:
            with self.subTest(next=next_url):
                self.client.logout()
                form_data = {"username": "olduser", "password": PASSWORD, "next": next_url}

                response = self.client.post(reverse("login"), form_data)

                self.assertRedirects(response, expected_url, fetch_redirect_response=False)
