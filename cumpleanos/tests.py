from datetime import date, timedelta
from unittest.mock import patch
from django.test import TestCase
from django.urls import reverse


class CalcularCumpleanosTests(TestCase):

    def setUp(self):
        self.url = reverse('calcular_cumpleanos')

    def test_carga_inicial_formulario(self):
        """Verifica que la vista GET cargue correctamente el formulario."""
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Calcular edad')

    @patch('cumpleanos.views.timezone.localdate')
    def test_escenario_es_cumpleanos(self, mock_localdate):
        """Verifica el cálculo de edad y activación de cuenta regresiva cuando hoy es el cumpleaños."""
        mock_localdate.return_value = date(2026, 11, 25)
        response = self.client.post(self.url, {
            'nombre': 'Carlos Gómez',
            'fecha_nacimiento': '2000-11-25'
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['edad'], 26)
        self.assertTrue(response.context['es_cumpleanos'])
        self.assertContains(response, 'Iniciando cuenta regresiva de celebración:')

    @patch('cumpleanos.views.timezone.localdate')
    def test_escenario_no_es_cumpleanos(self, mock_localdate):
        """Verifica el mensaje 'Buena suerte para la próxima.' cuando no coincide la fecha."""
        mock_localdate.return_value = date(2026, 11, 25)
        response = self.client.post(self.url, {
            'nombre': 'Ana Martínez',
            'fecha_nacimiento': '1998-05-10'
        })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['edad'], 28)
        self.assertFalse(response.context['es_cumpleanos'])
        self.assertContains(response, 'Buena suerte para la próxima.')

    @patch('cumpleanos.views.timezone.localdate')
    def test_fecha_nacimiento_futura_retorna_error(self, mock_localdate):
        """Verifica que una fecha posterior al día actual sea rechazada."""
        hoy = date(2026, 11, 25)
        mock_localdate.return_value = hoy
        fecha_futura = (hoy + timedelta(days=5)).strftime('%Y-%m-%d')
        response = self.client.post(self.url, {
            'nombre': 'Usuario Futuro',
            'fecha_nacimiento': fecha_futura
        })
        self.assertEqual(response.status_code, 200)
        self.assertIn('error', response.context)
        self.assertContains(response, 'no puede ser posterior a la fecha actual')
