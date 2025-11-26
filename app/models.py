from django.db import models

class Suscripcion(models.Model):

    FACTURACION_CHOICES = [
        ('M', 'Mensual'),
        ('A', 'Anual'),
        ('T', 'Trimestral')
    ]

    nombre = models.CharField(max_length=100)
    coste = models.DecimalField(max_digits=10, decimal_places=2)
    ciclo_facturacion = models.CharField(max_length=1, choices=FACTURACION_CHOICES, default='M')
    fecha_inicio = models.DateField()
    activa = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} - {self.coste}"

    def coste_mensual(self):
        if self.ciclo_facturacion == 'A':
            return self.coste / 12
        elif self.ciclo_facturacion == 'T':
            return self.coste / 3
        return self.coste