
from django.contrib import admin
from django.utils import timezone
from datetime import timedelta
from .models import Appointment


class DateAppointmentFilter(admin.SimpleListFilter):
    title = 'Appointment Date'
    parameter_name = 'appointment_date'

    def lookups(self, request, model_admin):
        return [
            ('today', 'Today'),
            ('upcoming', 'Upcoming appointments'),
            ('week', 'This week'),
        ]

    def queryset(self, request, queryset):
        today = timezone.localdate()
        now = timezone.now()

        if self.value() == 'today':
            return queryset.filter(appointment_date__date=today)

        if self.value() == 'upcoming':
            return queryset.filter(appointment_date__gt=now)

        if self.value() == 'week':
            start_week = today - timedelta(days=today.weekday())
            end_week = start_week + timedelta(days=7)

            return queryset.filter(
                appointment_date__date__gte=start_week,
                appointment_date__date__lt=end_week
            )

        return queryset


@admin.action(description="Make selected appointments confirmed")
def confirmed_appointment(modeladmin, request, queryset):
    queryset.update(status='CONFIRMED')


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):

    list_display = (
        'reason',
        'status',
        'duration_minutes',
        'appointment_date',
        'doctor',
        'patient',
    )

    list_filter = (
        DateAppointmentFilter,
        'status',
    )

    actions = [confirmed_appointment]
