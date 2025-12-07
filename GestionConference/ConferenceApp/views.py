from django.shortcuts import render
from .models import Conference
from django.urls import reverse_lazy 
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .forms import ConferenceModel
from django.contrib.auth.mixins import LoginRequiredMixin
# Create your views here.
def all_confereces(request):
    conferences=Conference.objects.all()
    return render(request,'conference/list.html',{'list':conferences})

class ConferenceList(ListView):
    model = Conference
    context_object_name = 'list'
    ordering = ['start_date'] #facultatif
    template_name = 'conference/list.html'

class ConferenceDetails(DetailView):
    model = Conference
    context_object_name = 'conference'
    template_name = 'conference/details.html'

class conferenceCreate(LoginRequiredMixin,CreateView):
    model=Conference
    template_name="conference/conference_form.html"
    #fields="__all__"
    form_class=ConferenceModel
    success_url=reverse_lazy('conference_list')

class conferenceUpdate(LoginRequiredMixin,UpdateView):
    model=Conference
    template_name="conference/conference_form.html"
    #fields="__all__"
    form_class=ConferenceModel
    success_url=reverse_lazy('conference_list')

class conferenceDelete(LoginRequiredMixin,DeleteView):
    model=Conference
    template_name="conference/conference_confirm_delete.html"
    success_url=reverse_lazy('conference_list')
