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
