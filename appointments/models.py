from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone

class Client(models.Model):
    name = models.CharField(max_length=150, verbose_name="Nome")
    email = models.EmailField(unique=True, verbose_name="Email")
    phone = models.CharField(max_length=20, verbose_name="Telefone")

    def __str__(self):
        return self.name

class Service(models.Model):
    name = models.CharField(max_length=150, verbose_name="Nome do Serviço")
    description = models.TextField(blank=True, verbose_name="Descrição")
    price = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Preço (€)")

    def clean(self):
        if self.price < 0:
            raise ValidationError({'price': 'O preço não pode ser negativo.'})

    def __str__(self):
        return f"{self.name} ({self.price}€)"

class Appointment(models.Model):
    STATUS_CHOICES = [
        ('Pendente', 'Pendente'),
        ('Confirmada', 'Confirmada'),
        ('Cancelada', 'Cancelada'),
    ]

    client = models.ForeignKey(Client, on_delete=models.CASCADE, verbose_name="Cliente")
    service = models.ForeignKey(Service, on_delete=models.CASCADE, verbose_name="Serviço")
    date_time = models.DateTimeField(verbose_name="Data e Hora")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pendente', verbose_name="Estado")

    def clean(self):
        if self.date_time and self.date_time < timezone.now():
            raise ValidationError({'date_time': 'A marcação não pode ser agendada para o passado.'})
        
        # Prevent double booking
        if self.date_time:
            conflicting_appointments = Appointment.objects.filter(date_time=self.date_time).exclude(pk=self.pk)
            if conflicting_appointments.exists():
                raise ValidationError({'date_time': 'Este horário já se encontra ocupado por outra marcação.'})

    def __str__(self):
        return f"{self.client.name} - {self.service.name} em {self.date_time.strftime('%Y-%m-%d %H:%M')}"
