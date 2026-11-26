from django.contrib.auth.models import User
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from academia.models import Curso


class AcademiaTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('cargar_datos', verbosity=0)

    def test_cinco_registros_por_tabla(self):
        from academia.models import Idioma, Matricula, Profesor
        for modelo in (Idioma, Profesor, Curso, Matricula):
            self.assertGreaterEqual(modelo.objects.count(), 5)

    def test_anonimo_redirige_a_login(self):
        r = self.client.get(reverse('curso_create'))
        self.assertRedirects(r, f"{reverse('login')}?next={reverse('curso_create')}")

    def test_id_inexistente_da_404(self):
        self.assertEqual(self.client.get(reverse('curso_detail', args=[9999])).status_code, 404)

    def test_consultor_crea_curso_y_ve_mensaje(self):
        self.client.login(username='consultor', password='Consultor12345*')
        data = {'titulo': 'Test', 'idioma': 1, 'nivel': 'A1', 'precio': '10.00',
                'fecha_inicio': '2026-09-01', 'descripcion': ''}
        from academia.models import Idioma
        data['idioma'] = Idioma.objects.first().pk
        r = self.client.post(reverse('curso_create'), data, follow=True)
        self.assertContains(r, 'Curso creado exitosamente.')

    def test_consultor_no_edita_curso_ajeno(self):
        self.client.login(username='consultor', password='Consultor12345*')
        ajeno = Curso.objects.exclude(creado_por__username='consultor').first()
        self.assertEqual(self.client.get(reverse('curso_update', args=[ajeno.pk])).status_code, 403)

    def test_consultor_no_crea_idioma(self):
        self.client.login(username='consultor', password='Consultor12345*')
        self.assertEqual(self.client.get(reverse('idioma_create')).status_code, 403)

    def test_administrador_edita_todo(self):
        self.client.login(username='admin_grupo', password='Admin12345*')
        c = Curso.objects.first()
        self.assertEqual(self.client.get(reverse('curso_update', args=[c.pk])).status_code, 200)

    def test_logout_solo_post(self):
        self.client.login(username='consultor', password='Consultor12345*')
        self.assertEqual(self.client.get(reverse('logout')).status_code, 405)
        self.assertEqual(self.client.post(reverse('logout')).status_code, 302)

    def test_registro_nuevo_usuario_es_consultor(self):
        r = self.client.post(reverse('registro'), {
            'username': 'nuevo', 'email': 'n@n.com',
            'password1': 'ClaveSegura987*', 'password2': 'ClaveSegura987*'})
        self.assertEqual(r.status_code, 302)
        self.assertTrue(User.objects.get(username='nuevo').groups.filter(name='consultores').exists())
