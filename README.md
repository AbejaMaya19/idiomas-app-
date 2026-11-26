# Academia de Idiomas (idiomas-app)

**Tema asignado:** Aprendizaje de idiomas  
**Autor:** Ariel Chuquimarca — UTE  
Aplicación web en Django con CRUD, autenticación y control de acceso por grupos.

## Modelo de datos (4 tablas)

```
Idioma 1 ───< Curso >─── 1 Profesor        Profesor >───< Idioma  (ManyToMany)
                 1
                 │
                 ^
            Matricula
```

| Modelo | Campos principales | Relaciones |
|---|---|---|
| `Idioma` | nombre, código, dificultad (choices), descripción, fecha_registro | `cursos` (inversa FK de Curso), `profesores` (inversa M2M) |
| `Profesor` | nombres, apellidos, email, fecha_contratacion | **M2M** → Idioma (`related_name='profesores'`) |
| `Curso` | título, nivel (choices), precio (Decimal), fecha_inicio, descripción | **FK** → Idioma (`cursos`, PROTECT), **FK** → Profesor (`cursos`, SET_NULL) |
| `Matricula` | estudiante, email, fecha_matricula, estado (choices), nota_final | **FK** → Curso (`matriculas`, CASCADE) |

Todos tienen `creado_por = ForeignKey(User)` para la regla de propiedad.

## Levantar el proyecto desde cero

```bash
git clone <URL-DEL-REPOSITORIO>
cd idiomas-app
python -m venv venv
venv\Scripts\activate        # Windows  (Linux/Mac: source venv/bin/activate)
pip install -r requirements.txt
python manage.py migrate
python manage.py cargar_datos   # crea grupos, usuarios y datos de prueba
python manage.py runserver
```

Abrir http://127.0.0.1:8000/

## Datos de prueba y grupos

- `python manage.py crear_grupos` → crea los grupos `administradores` y `consultores` con sus permisos (por código).
- `python manage.py cargar_datos` → llama a `crear_grupos`, crea los usuarios y carga 6 idiomas, 5 profesores, 6 cursos y 7 matrículas (se puede ejecutar varias veces).

| Usuario | Contraseña | Grupo |
|---|---|---|
| `admin` | `Admin12345*` | Superusuario |
| `admin_grupo` | `Admin12345*` | administradores |
| `consultor` | `Consultor12345*` | consultores |

### Permisos
- **administradores:** crear, editar, eliminar y ver las 4 entidades.
- **consultores:** ver listados y detalles; crear cursos (entidad principal); editar/eliminar **solo los cursos que ellos crearon**.
- Los usuarios que se registran quedan automáticamente en `consultores`.
- Regla de propiedad: solo el creador (o un administrador) edita o elimina un registro.

## Pruebas

```bash
python manage.py test academia
```
