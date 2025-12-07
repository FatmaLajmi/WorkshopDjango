from django.urls import path
from .views import *
#from. import views
urlpatterns=[
    #path("list/", views.all_confereces, name='conference_list'),
    path("list/",ConferenceList.as_view(),name='conference_list'),
    path("details/<int:pk>/",ConferenceDetails.as_view(),name='conference_details'),
    path("form/",conferenceCreate.as_view(),name='conference_form'),
    path("<int:pk>/edit/",conferenceUpdate.as_view(),name='conference_edit'),
    path("<int:pk>/delete/",conferenceDelete.as_view(),name='conference_delete'),
]