from django.urls import path
from .views import *

urlpatterns = [
    path('', AnnouncementListView.as_view(), name='announcement_list'),
    path('create/', AnnouncementCreateView.as_view(), name='announcement_create'),
    path('<int:pk>/', AnnouncementDetailView.as_view(), name='announcement_detail'),
]