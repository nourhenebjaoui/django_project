from django.http import HttpResponse, Http404
from django.shortcuts import render
from django.views.generic import ListView
from .models import Specialty


def home(req, name):
    return HttpResponse(f"Hello {name}!!")


class ListSpecialitiesView(ListView):
    model = Specialty
    template_name = "accounts/liste.html"
    context_object_name = "specialities"


def detailSpeciality(req, id):
    try:
        speciality = Specialty.objects.get(pk=id)
        liste_doc = speciality.doctors.all()
    except Specialty.DoesNotExist:
        raise Http404("Speciality not found")
    return render(req, "accounts/detail_speciality.html",
                  {'spec': speciality, 'liste': liste_doc})