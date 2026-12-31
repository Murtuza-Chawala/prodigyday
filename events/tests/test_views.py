from django.test import SimpleTestCase, TestCase

from events.models import TextPage

from events.views import how_many_years


class YearLabelTest(SimpleTestCase):
    def test_current_year(self):
        self.assertEqual(how_many_years(0), 'текущий год')

    def test_previous_years(self):
        for years, label in ((1, '1 год назад'), (3, '3 года назад'),
                             (10, '10 лет назад')):
            with self.subTest(years=years):
                self.assertEqual(how_many_years(years), label)


class PageRoutingTest(TestCase):
    def test_missing_text_page_returns_404(self):
        self.client.raise_request_exception = False
        self.assertEqual(self.client.get('/missing-page/').status_code, 404)

    def test_existing_text_page_still_returns_200(self):
        TextPage.objects.create(slug='about-test', title='Example',
                                text='Synthetic page text')
        response = self.client.get('/about-test/')
        self.assertContains(response, 'Synthetic page text')

    def test_invalid_calendar_years_return_404(self):
        for year in (0, 10000):
            with self.subTest(year=year):
                response = self.client.get(f'/{year}/')
                self.assertEqual(response.status_code, 404)

    def test_empty_valid_year_keeps_archive_page(self):
        self.assertEqual(self.client.get('/2000/').status_code, 200)
