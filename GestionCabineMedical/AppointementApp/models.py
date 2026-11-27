
from django.db import models
from django.core.validators import FileExtensionValidator
from django.utils import timezone
from django.core.exceptions import ValidationError


class Appointment(models.Model):

    class Status(models.TextChoices):
        PENDING = 'PENDING', 'En attente'
        CONFIRMED = 'CONFIRMED', 'Confirmé'
        CANCELLED = 'CANCELLED', 'Annulé'

    reason = models.TextField()

    prescription = models.FileField(
        blank=True,
        upload_to='prescriptions/',
        validators=[
            FileExtensionValidator(allowed_extensions=['pdf'])
        ]
    )

    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING
    )

    duration_minutes = models.PositiveIntegerField(default=30)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    doctor = models.ForeignKey(
        'AccountApp.Doctor',
        on_delete=models.CASCADE,
        related_name='appointments'
    )

    patient = models.ForeignKey(
        'AccountApp.Patient',
        on_delete=models.CASCADE,
        related_name='appointments'
    )

    appointment_date = models.DateTimeField()

    def clean(self):
        super().clean()

        if not self.appointment_date:
            return

        original_date = None

        if self.pk:
            original_date = type(self).objects.filter(
                pk=self.pk
            ).values_list('appointment_date', flat=True).first()

        date_is_new_or_modified = (
            self._state.adding or
            (
                original_date is not None
                and original_date != self.appointment_date
            )
        )

        if date_is_new_or_modified and self.appointment_date <= timezone.now():
            raise ValidationError({
                'appointment_date': 'Appointment date must be in the future.'
            })

    class Meta:
        ordering = ['appointment_date']

        constraints = [
            models.UniqueConstraint(
                fields=['doctor', 'appointment_date'],
                name='unique_appointment_per_doctor'
            )
        ]
    def __str__(self):
                return f"Pa.{self.reason}  " 