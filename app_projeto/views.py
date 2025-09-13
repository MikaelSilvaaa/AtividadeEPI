from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from .models import Colaborador
from .forms import ColaboradorForm

class ColaboradorListView(ListView):
    model = Colaborador
    template_name = 'colaboradores/list.html'
    context_object_name = 'colaboradores'
    paginate_by = 10

class ColaboradorCreateView(CreateView):
    model = Colaborador
    form_class = ColaboradorForm
    template_name = 'colaboradores/form.html'
    success_url = reverse_lazy('colaboradores:lista')

class ColaboradorUpdateView(UpdateView):
    model = Colaborador
    form_class = ColaboradorForm
    template_name = 'colaboradores/form.html'
    success_url = reverse_lazy('colaboradores:lista')

class ColaboradorDeleteView(DeleteView):
    model = Colaborador
    template_name = 'colaboradores/confirm_delete.html'
    success_url = reverse_lazy('colaboradores:lista')

class ColaboradorDetailView(DetailView):
    model = Colaborador
    template_name = 'colaboradores/detail.html'
    context_object_name = 'colaborador'

class ColaboradorSearchView(ListView):
    model = Colaborador