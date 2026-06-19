from django.shortcuts import render
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Client, Service, Appointment
from .forms import ClientForm, ServiceForm, AppointmentForm
from django.utils import timezone

from django.db.models import Sum

@login_required
def home(request):
    # Calculate total revenue from confirmed appointments
    confirmed_appointments = Appointment.objects.filter(status='Confirmada')
    total_revenue = confirmed_appointments.aggregate(total=Sum('service__price'))['total'] or 0.0

    # Data for the chart
    pending_count = Appointment.objects.filter(status='Pendente').count()
    confirmed_count = confirmed_appointments.count()
    canceled_count = Appointment.objects.filter(status='Cancelada').count()

    return render(request, 'appointments/home.html', {
        'total_clients': Client.objects.count(),
        'total_services': Service.objects.count(),
        'upcoming_appointments': Appointment.objects.filter(date_time__gte=timezone.now()).count(),
        'total_revenue': total_revenue,
        'chart_data': [pending_count, confirmed_count, canceled_count],
    })

# --- Client CRUD ---
@method_decorator(login_required, name='dispatch')
class ClientListView(ListView):
    model = Client
    template_name = 'appointments/client_list.html'
    context_object_name = 'clients'

@method_decorator(login_required, name='dispatch')
class ClientCreateView(CreateView):
    model = Client
    form_class = ClientForm
    template_name = 'appointments/client_form.html'
    success_url = reverse_lazy('client_list')

@method_decorator(login_required, name='dispatch')
class ClientUpdateView(UpdateView):
    model = Client
    form_class = ClientForm
    template_name = 'appointments/client_form.html'
    success_url = reverse_lazy('client_list')

@method_decorator(login_required, name='dispatch')
class ClientDeleteView(DeleteView):
    model = Client
    template_name = 'appointments/client_confirm_delete.html'
    success_url = reverse_lazy('client_list')

@method_decorator(login_required, name='dispatch')
class ClientDetailView(DetailView):
    model = Client
    template_name = 'appointments/client_detail.html'
    context_object_name = 'client'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Appointments for this client
        client_appointments = Appointment.objects.filter(client=self.object).order_by('-date_time')
        context['client_appointments'] = client_appointments
        
        # Calculate total lifetime value for this client (Confirmed only)
        confirmed_client_appointments = client_appointments.filter(status='Confirmada')
        total_spent = confirmed_client_appointments.aggregate(total=Sum('service__price'))['total'] or 0.0
        context['total_spent'] = total_spent
        
        return context

# --- Service CRUD ---
@method_decorator(login_required, name='dispatch')
class ServiceListView(ListView):
    model = Service
    template_name = 'appointments/service_list.html'
    context_object_name = 'services'

@method_decorator(login_required, name='dispatch')
class ServiceCreateView(CreateView):
    model = Service
    form_class = ServiceForm
    template_name = 'appointments/service_form.html'
    success_url = reverse_lazy('service_list')

@method_decorator(login_required, name='dispatch')
class ServiceUpdateView(UpdateView):
    model = Service
    form_class = ServiceForm
    template_name = 'appointments/service_form.html'
    success_url = reverse_lazy('service_list')

@method_decorator(login_required, name='dispatch')
class ServiceDeleteView(DeleteView):
    model = Service
    template_name = 'appointments/service_confirm_delete.html'
    success_url = reverse_lazy('service_list')

# --- Appointment CRUD ---
@method_decorator(login_required, name='dispatch')
class AppointmentListView(ListView):
    model = Appointment
    template_name = 'appointments/appointment_list.html'
    context_object_name = 'appointments'

    def get_queryset(self):
        queryset = super().get_queryset()
        # Filter for future appointments if requested
        if self.request.GET.get('future_only'):
            queryset = queryset.filter(date_time__gte=timezone.now())
        # Filter by client name
        client_query = self.request.GET.get('client')
        if client_query:
            queryset = queryset.filter(client__name__icontains=client_query)
        return queryset.order_by('date_time')

@method_decorator(login_required, name='dispatch')
class AppointmentDetailView(DetailView):
    model = Appointment
    template_name = 'appointments/appointment_detail.html'
    context_object_name = 'appointment'

@method_decorator(login_required, name='dispatch')
class AppointmentCreateView(CreateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = 'appointments/appointment_form.html'
    success_url = reverse_lazy('appointment_list')

@method_decorator(login_required, name='dispatch')
class AppointmentUpdateView(UpdateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = 'appointments/appointment_form.html'
    success_url = reverse_lazy('appointment_list')

@method_decorator(login_required, name='dispatch')
class AppointmentDeleteView(DeleteView):
    model = Appointment
    template_name = 'appointments/appointment_confirm_delete.html'
    success_url = reverse_lazy('appointment_list')
