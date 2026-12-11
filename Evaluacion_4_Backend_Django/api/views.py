from django.urls import reverse_lazy
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.views.generic import (
    TemplateView,
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)
from rest_framework import viewsets
from rest_framework.permissions import DjangoModelPermissions
from .models import Categoria, Producto, Cliente, Pedido
from .serializers import (
    CategoriaSerializer,
    ProductoSerializer,
    ClienteSerializer,
    PedidoSerializer,
)
from .forms import CategoriaForm, ProductoForm, ClienteForm, PedidoForm


# =========================================================
# 1. API REST VIEWSETS (Protegidos con DjangoModelPermissions)
# =========================================================

class CategoriaViewSet(viewsets.ModelViewSet):
    '''
    Endpoint API REST para gestionar Categorías.
    Requiere autenticación y permisos del modelo api.Categoria.
    '''
    queryset = Categoria.objects.all().order_by('id')
    serializer_class = CategoriaSerializer
    permission_classes = [DjangoModelPermissions]


class ProductoViewSet(viewsets.ModelViewSet):
    '''
    Endpoint API REST para gestionar Productos.
    Requiere autenticación y permisos del modelo api.Producto.
    '''
    queryset = Producto.objects.all().order_by('id')
    serializer_class = ProductoSerializer
    permission_classes = [DjangoModelPermissions]


class ClienteViewSet(viewsets.ModelViewSet):
    '''
    Endpoint API REST para gestionar Clientes.
    Requiere autenticación y permisos del modelo api.Cliente.
    '''
    queryset = Cliente.objects.all().order_by('id')
    serializer_class = ClienteSerializer
    permission_classes = [DjangoModelPermissions]


class PedidoViewSet(viewsets.ModelViewSet):
    '''
    Endpoint API REST para gestionar Pedidos.
    Requiere autenticación y permisos del modelo api.Pedido.
    '''
    queryset = Pedido.objects.all().order_by('id')
    serializer_class = PedidoSerializer
    permission_classes = [DjangoModelPermissions]


# =========================================================
# 2. VISTA PRINCIPAL PROTEGIDA (Requiere Inicio de Sesión)
# =========================================================

class HomeView(LoginRequiredMixin, TemplateView):
    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_categorias'] = Categoria.objects.count()
        context['total_productos'] = Producto.objects.count()
        context['total_clientes'] = Cliente.objects.count()
        context['total_pedidos'] = Pedido.objects.count()
        return context


# =========================================================
# 3. CRUD CBV - CATEGORÍA (Login + Permisos por Acción)
# =========================================================

class CategoriaListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Categoria
    template_name = 'categorias/categoria_list.html'
    context_object_name = 'categorias'
    ordering = ['id']
    permission_required = 'api.view_categoria'
    raise_exception = True


class CategoriaDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Categoria
    template_name = 'categorias/categoria_detail.html'
    context_object_name = 'categoria'
    permission_required = 'api.view_categoria'
    raise_exception = True


class CategoriaCreateView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, CreateView):
    model = Categoria
    form_class = CategoriaForm
    template_name = 'categorias/categoria_form.html'
    success_url = reverse_lazy('categoria-list')
    success_message = 'Categoría "%(nombre)s" creada correctamente.'
    permission_required = 'api.add_categoria'
    raise_exception = True

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Nueva Categoría'
        context['boton_texto'] = 'Guardar Categoría'
        return context


class CategoriaUpdateView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Categoria
    form_class = CategoriaForm
    template_name = 'categorias/categoria_form.html'
    success_url = reverse_lazy('categoria-list')
    success_message = 'Categoría "%(nombre)s" actualizada correctamente.'
    permission_required = 'api.change_categoria'
    raise_exception = True

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = f'Editar Categoría: {self.object.nombre}'
        context['boton_texto'] = 'Actualizar Categoría'
        return context


class CategoriaDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Categoria
    template_name = 'categorias/categoria_confirm_delete.html'
    context_object_name = 'categoria'
    success_url = reverse_lazy('categoria-list')
    permission_required = 'api.delete_categoria'
    raise_exception = True

    def form_valid(self, form):
        messages.success(self.request, f'Categoría "{self.object.nombre}" eliminada correctamente.')
        return super().form_valid(form)


# =========================================================
# 4. CRUD CBV - PRODUCTO (Login + Permisos por Acción)
# =========================================================

class ProductoListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Producto
    template_name = 'productos/producto_list.html'
    context_object_name = 'productos'
    ordering = ['id']
    permission_required = 'api.view_producto'
    raise_exception = True


class ProductoDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Producto
    template_name = 'productos/producto_detail.html'
    context_object_name = 'producto'
    permission_required = 'api.view_producto'
    raise_exception = True


class ProductoCreateView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, CreateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'productos/producto_form.html'
    success_url = reverse_lazy('producto-list')
    success_message = 'Producto "%(nombre)s" creado correctamente.'
    permission_required = 'api.add_producto'
    raise_exception = True

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Nuevo Producto'
        context['boton_texto'] = 'Guardar Producto'
        return context


class ProductoUpdateView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'productos/producto_form.html'
    success_url = reverse_lazy('producto-list')
    success_message = 'Producto "%(nombre)s" actualizado correctamente.'
    permission_required = 'api.change_producto'
    raise_exception = True

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = f'Editar Producto: {self.object.nombre}'
        context['boton_texto'] = 'Actualizar Producto'
        return context


class ProductoDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Producto
    template_name = 'productos/producto_confirm_delete.html'
    context_object_name = 'producto'
    success_url = reverse_lazy('producto-list')
    permission_required = 'api.delete_producto'
    raise_exception = True

    def form_valid(self, form):
        messages.success(self.request, f'Producto "{self.object.nombre}" eliminado correctamente.')
        return super().form_valid(form)


# =========================================================
# 5. CRUD CBV - CLIENTE (Login + Permisos por Acción)
# =========================================================

class ClienteListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Cliente
    template_name = 'clientes/cliente_list.html'
    context_object_name = 'clientes'
    ordering = ['id']
    permission_required = 'api.view_cliente'
    raise_exception = True


class ClienteDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Cliente
    template_name = 'clientes/cliente_detail.html'
    context_object_name = 'cliente'
    permission_required = 'api.view_cliente'
    raise_exception = True


class ClienteCreateView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, CreateView):
    model = Cliente
    form_class = ClienteForm
    template_name = 'clientes/cliente_form.html'
    success_url = reverse_lazy('cliente-list')
    success_message = 'Cliente "%(nombre)s" registrado correctamente.'
    permission_required = 'api.add_cliente'
    raise_exception = True

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Nuevo Cliente'
        context['boton_texto'] = 'Guardar Cliente'
        return context


class ClienteUpdateView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Cliente
    form_class = ClienteForm
    template_name = 'clientes/cliente_form.html'
    success_url = reverse_lazy('cliente-list')
    success_message = 'Cliente "%(nombre)s" actualizado correctamente.'
    permission_required = 'api.change_cliente'
    raise_exception = True

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = f'Editar Cliente: {self.object.nombre}'
        context['boton_texto'] = 'Actualizar Cliente'
        return context


class ClienteDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Cliente
    template_name = 'clientes/cliente_confirm_delete.html'
    context_object_name = 'cliente'
    success_url = reverse_lazy('cliente-list')
    permission_required = 'api.delete_cliente'
    raise_exception = True

    def form_valid(self, form):
        messages.success(self.request, f'Cliente "{self.object.nombre}" eliminado correctamente.')
        return super().form_valid(form)


# =========================================================
# 6. CRUD CBV - PEDIDO (Login + Permisos por Acción)
# =========================================================

class PedidoListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Pedido
    template_name = 'pedidos/pedido_list.html'
    context_object_name = 'pedidos'
    ordering = ['id']
    permission_required = 'api.view_pedido'
    raise_exception = True


class PedidoDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Pedido
    template_name = 'pedidos/pedido_detail.html'
    context_object_name = 'pedido'
    permission_required = 'api.view_pedido'
    raise_exception = True


class PedidoCreateView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, CreateView):
    model = Pedido
    form_class = PedidoForm
    template_name = 'pedidos/pedido_form.html'
    success_url = reverse_lazy('pedido-list')
    success_message = 'Pedido registrado correctamente.'
    permission_required = 'api.add_pedido'
    raise_exception = True

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Nuevo Pedido'
        context['boton_texto'] = 'Guardar Pedido'
        return context


class PedidoUpdateView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Pedido
    form_class = PedidoForm
    template_name = 'pedidos/pedido_form.html'
    success_url = reverse_lazy('pedido-list')
    success_message = 'Pedido #%(id)s actualizado correctamente.'
    permission_required = 'api.change_pedido'
    raise_exception = True

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = f'Editar Pedido #{self.object.id}'
        context['boton_texto'] = 'Actualizar Pedido'
        return context


class PedidoDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Pedido
    template_name = 'pedidos/pedido_confirm_delete.html'
    context_object_name = 'pedido'
    success_url = reverse_lazy('pedido-list')
    permission_required = 'api.delete_pedido'
    raise_exception = True

    def form_valid(self, form):
        messages.success(self.request, f'Pedido #{self.object.id} eliminado correctamente.')
        return super().form_valid(form)
