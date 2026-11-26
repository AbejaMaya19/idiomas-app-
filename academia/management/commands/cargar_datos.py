from datetime import date
from decimal import Decimal

from django.contrib.auth.models import Group, User
from django.core.management import call_command
from django.core.management.base import BaseCommand

from academia.models import Curso, Idioma, Matricula, Profesor


class Command(BaseCommand):
    help = 'Carga datos de prueba (idempotente): grupos, usuarios y 5+ registros por tabla.'

    def handle(self, *args, **options):
        call_command('crear_grupos')

        # ---- usuarios de prueba ----
        admin, c = User.objects.get_or_create(
            username='admin', defaults={'email': 'admin@academia.com',
                                        'is_staff': True, 'is_superuser': True})
        if c:
            admin.set_password('Admin12345*'); admin.save()
        adm, c = User.objects.get_or_create(
            username='admin_grupo', defaults={'email': 'adm@academia.com', 'is_staff': True})
        if c:
            adm.set_password('Admin12345*'); adm.save()
        adm.groups.add(Group.objects.get(name='administradores'))
        con, c = User.objects.get_or_create(
            username='consultor', defaults={'email': 'consultor@academia.com'})
        if c:
            con.set_password('Consultor12345*'); con.save()
        con.groups.add(Group.objects.get(name='consultores'))

        # ---- idiomas ----
        datos_idiomas = [
            ('Inglés', 'en', 'MED'), ('Francés', 'fr', 'MED'), ('Alemán', 'de', 'DIF'),
            ('Italiano', 'it', 'FAC'), ('Portugués', 'pt', 'FAC'), ('Japonés', 'ja', 'DIF'),
        ]
        idiomas = {}
        for nombre, cod, dif in datos_idiomas:
            idiomas[cod], _ = Idioma.objects.get_or_create(
                codigo=cod, defaults={'nombre': nombre, 'dificultad': dif,
                                      'descripcion': f'Curso de {nombre}.', 'creado_por': adm})

        # ---- profesores ----
        datos_prof = [
            ('Laura', 'Gómez', 'laura@academia.com', ['en', 'fr']),
            ('Carlos', 'Pérez', 'carlos@academia.com', ['de']),
            ('Marta', 'Rossi', 'marta@academia.com', ['it', 'pt']),
            ('Kenji', 'Tanaka', 'kenji@academia.com', ['ja', 'en']),
            ('Sofía', 'Andrade', 'sofia@academia.com', ['en', 'pt']),
        ]
        profes = []
        for nom, ape, mail, langs in datos_prof:
            p, _ = Profesor.objects.get_or_create(
                email=mail, defaults={'nombres': nom, 'apellidos': ape,
                                      'fecha_contratacion': date(2024, 3, 1),
                                      'creado_por': adm})
            p.idiomas.set([idiomas[x] for x in langs])
            profes.append(p)

        # ---- cursos ----
        datos_cursos = [
            ('Inglés Conversacional', 'en', 0, 'B1', '120.00', date(2026, 2, 2), adm),
            ('Francés para Viajeros', 'fr', 0, 'A2', '95.50', date(2026, 3, 9), con),
            ('Alemán desde Cero', 'de', 1, 'A1', '110.00', date(2026, 4, 6), adm),
            ('Italiano Básico', 'it', 2, 'A1', '80.00', date(2026, 5, 4), con),
            ('Japonés JLPT N5', 'ja', 3, 'A2', '150.00', date(2026, 6, 1), adm),
            ('Portugués de Negocios', 'pt', 4, 'B2', '130.00', date(2026, 7, 6), adm),
        ]
        cursos = []
        for tit, cod, ip, niv, pre, fec, autor in datos_cursos:
            c_, _ = Curso.objects.get_or_create(
                titulo=tit, defaults={'idioma': idiomas[cod], 'profesor': profes[ip],
                                      'nivel': niv, 'precio': Decimal(pre),
                                      'fecha_inicio': fec, 'creado_por': autor,
                                      'descripcion': f'{tit}: clases en vivo y práctica.'})
            cursos.append(c_)

        # ---- matrículas ----
        datos_mat = [
            ('Ana Torres', 'ana@mail.com', 0, 'ACT', None),
            ('Luis Vega', 'luis@mail.com', 0, 'COM', '9.00'),
            ('María Ruiz', 'maria@mail.com', 1, 'ACT', None),
            ('Pedro Salas', 'pedro@mail.com', 2, 'RET', None),
            ('Elena Mora', 'elena@mail.com', 3, 'ACT', None),
            ('Diego Paz', 'diego@mail.com', 4, 'COM', '8.50'),
            ('Valeria Cruz', 'vale@mail.com', 5, 'ACT', None),
        ]
        for est, mail, ic, estado, nota in datos_mat:
            Matricula.objects.get_or_create(
                estudiante=est, curso=cursos[ic],
                defaults={'email_estudiante': mail, 'fecha_matricula': date(2026, 2, 15),
                          'estado': estado, 'nota_final': Decimal(nota) if nota else None,
                          'creado_por': adm})

        self.stdout.write(self.style.SUCCESS(
            f'Datos cargados: {Idioma.objects.count()} idiomas, {Profesor.objects.count()} '
            f'profesores, {Curso.objects.count()} cursos, {Matricula.objects.count()} matrículas.'))
