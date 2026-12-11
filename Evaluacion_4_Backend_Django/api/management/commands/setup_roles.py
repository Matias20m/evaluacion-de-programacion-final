from decimal import Decimal
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User, Group, Permission
from django.contrib.contenttypes.models import ContentType
from api.models import Categoria, Producto, Cliente, Pedido


class Command(BaseCommand):
    help = "Configura grupos, permisos, usuarios de prueba y datos iniciales para la Evaluación N.° 4."

    def handle(self, *args, **options):
        modelos = [Categoria, Producto, Cliente, Pedido]
        content_types = [ContentType.objects.get_for_model(m) for m in modelos]

        permisos_todos = Permission.objects.filter(content_type__in=content_types)
        permisos_lectura = permisos_todos.filter(codename__startswith='view_')
        permisos_operador = permisos_todos.filter(codename__regex=r'^(view|add)_')

        # 1. Grupo Administradores (CRUD completo)
        grupo_admin, _ = Group.objects.get_or_create(name='Administradores')
        grupo_admin.permissions.set(permisos_todos)

        # 2. Grupo Consultores (Solo lectura: view_*)
        grupo_consultor, _ = Group.objects.get_or_create(name='Consultores')
        grupo_consultor.permissions.set(permisos_lectura)

        # 3. Grupo Operadores (Lectura y creación: view_*, add_*)
        grupo_operador, _ = Group.objects.get_or_create(name='Operadores')
        grupo_operador.permissions.set(permisos_operador)

        # 4. Superusuario admin
        admin_user, _ = User.objects.get_or_create(
            username='admin',
            defaults={'email': 'admin@inacap.cl', 'is_staff': True, 'is_superuser': True},
        )
        admin_user.is_staff = True
        admin_user.is_superuser = True
        admin_user.set_password('admin1234')
        admin_user.save()
        admin_user.groups.add(grupo_admin)

        # 5. Usuario Consultor (sin permisos de crear/editar/eliminar -> dispara 403)
        consultor_user, _ = User.objects.get_or_create(
            username='consultor',
            defaults={'email': 'consultor@inacap.cl', 'is_staff': False, 'is_superuser': False},
        )
        consultor_user.is_staff = False
        consultor_user.is_superuser = False
        consultor_user.set_password('consultor1234')
        consultor_user.save()
        consultor_user.groups.set([grupo_consultor])

        # 6. Usuario Operador (puede ver y crear, pero NO editar ni eliminar)
        operador_user, _ = User.objects.get_or_create(
            username='operador',
            defaults={'email': 'operador@inacap.cl', 'is_staff': False, 'is_superuser': False},
        )
        operador_user.is_staff = False
        operador_user.is_superuser = False
        operador_user.set_password('operador1234')
        operador_user.save()
        operador_user.groups.set([grupo_operador])

        # 7. Datos de ejemplo si la base de datos está vacía
        if not Categoria.objects.exists():
            cat1 = Categoria.objects.create(nombre='Electrónica', descripcion='Equipos computacionales y accesorios')
            cat2 = Categoria.objects.create(nombre='Periféricos', descripcion='Teclados, mouses y monitores')
            prod1 = Producto.objects.create(
                nombre='Notebook Gamer HP Pavilion',
                descripcion='Procesador Ryzen, 16GB RAM, SSD 512GB',
                precio=Decimal('749990.00'),
                stock=8,
                categoria=cat1,
            )
            prod2 = Producto.objects.create(
                nombre='Mouse Inalámbrico Logitech',
                descripcion='Sensor óptico de alta precisión',
                precio=Decimal('24990.00'),
                stock=25,
                categoria=cat2,
            )
            cli1 = Cliente.objects.create(
                nombre='Matías Núñez',
                email='matias.nunez@inacapmail.cl',
                telefono='+56 9 8765 4321',
            )
            pedido1 = Pedido.objects.create(
                cliente=cli1,
                total=Decimal('774980.00'),
                estado='completado',
            )
            pedido1.productos.set([prod1, prod2])

        self.stdout.write(self.style.SUCCESS("===================================================="))
        self.stdout.write(self.style.SUCCESS(" Roles, permisos, usuarios y datos cargados con éxito"))
        self.stdout.write(self.style.SUCCESS("===================================================="))
        self.stdout.write(" - Superusuario : admin     / admin1234     (Grupo: Administradores)")
        self.stdout.write(" - Consultor    : consultor / consultor1234 (Grupo: Consultores - Solo lectura)")
        self.stdout.write(" - Operador     : operador  / operador1234  (Grupo: Operadores - Ver y Crear)")
