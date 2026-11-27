from unittest import skipUnless

from django.db import connection
from django.test import TestCase

from .models import News, Post

ENTRY_MODELS = (Post, News)


def published_listing(model):
    """Запрос первой страницы списка: опубликованные, сначала новые, 5 штук

    Пример: published_listing(Post) -> WHERE is_published ORDER BY published_at DESC, created DESC LIMIT 5
    """
    return model.objects.filter(is_published=True).order_by("-published_at", "-created")[:5]


class EntryListingIndexTests(TestCase):
    """Проверяет индекс под список постов и новостей «сначала новые»"""

    def test_published_listing_index_exists(self):
        """content_post и content_news: индекс <таблица>_published_idx по (published_at, created)"""
        for model in ENTRY_MODELS:
            table_name = model._meta.db_table
            index_name = f"{table_name}_published_idx"
            with self.subTest(table=table_name):
                with connection.cursor() as cursor:
                    constraints = connection.introspection.get_constraints(cursor, table_name)
                self.assertIn(index_name, constraints)
                self.assertEqual(constraints[index_name]["columns"], ["published_at", "created"])

    @skipUnless(connection.vendor == "sqlite", "План запроса проверяется на SQLite, на котором идут тесты")
    def test_listing_query_uses_index_without_sorting(self):
        """План первой страницы: чтение из индекса, без временного B-дерева для сортировки"""
        for model in ENTRY_MODELS:
            with self.subTest(model=model.__name__):
                plan = published_listing(model).explain()
                self.assertIn(f"{model._meta.db_table}_published_idx", plan)
                self.assertNotIn("TEMP B-TREE", plan)
