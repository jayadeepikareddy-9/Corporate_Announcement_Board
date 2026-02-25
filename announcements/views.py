from django.views.generic import ListView, DetailView, CreateView
from django.urls import reverse_lazy
from .models import Announcement

class AnnouncementListView(ListView):
    model = Announcement
    template_name = 'announcements/list.html'
    context_object_name = 'announcements'
    ordering = ['-created_at']

class AnnouncementDetailView(DetailView):
    model = Announcement
    template_name = 'announcements/detail.html'

class AnnouncementCreateView(CreateView):
    model = Announcement
    fields = ['title', 'message']
    template_name = 'announcements/form.html'
    success_url = reverse_lazy('announcement_list')