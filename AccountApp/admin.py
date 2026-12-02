from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Doctor, Patient, Specialty
from AppointmentApp.models import Appointment


@admin.register(User)
class UserAdminPerso(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Informations", {
            'fields': ("email", "first_name", "last_name")
        }),
    )


class AppointmentStacked(admin.StackedInline):
    model = Appointment
    extra = 1


@admin.register(Doctor)
class DoctorPersoClass(admin.ModelAdmin):
    fields = (
        'username',
        'password',
        'first_name',
        'last_name',
        'email',
        'license_number',
        'phone',
        'specialties',
    )
    inlines = [AppointmentStacked]

    def get_readonly_fields(self, request, obj=None):
        if obj:
            return ['license_number']
        return []

    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        return super().save_model(request, obj, form, change)


@admin.register(Patient)
class PatientPersoClass(admin.ModelAdmin):
    fields = (
        'username',
        'password',
        'first_name',
        'last_name',
        'email',
        'national_id',
        'phone',
        'birth_date',
    )
    inlines = [AppointmentStacked]

    def get_readonly_fields(self, request, obj=None):
        if obj:
            return ['national_id']
        return []

    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        return super().save_model(request, obj, form, change)


admin.site.register(Specialty)