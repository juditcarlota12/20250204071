from django.urls import path
from . import views
from . import dashboard_views as d

urlpatterns = [
    path('', views.home, name='home'),

    path('dashboard/', d.overview, name='dashboard'),

    path('dashboard/profile/', d.profile_edit, name='dashboard_profile'),

    path('dashboard/messages/', d.message_list, name='dashboard_messages'),
    path('dashboard/messages/<int:pk>/', d.message_detail, name='dashboard_message'),
    path('dashboard/messages/<int:pk>/delete/', d.message_delete, name='dashboard_message_delete'),

    path('dashboard/<str:section>/', d.crud_list, name='dashboard_list'),
    path('dashboard/<str:section>/add/', d.crud_form, name='dashboard_add'),
    path('dashboard/<str:section>/<int:pk>/edit/', d.crud_form, name='dashboard_edit'),
    path('dashboard/<str:section>/<int:pk>/delete/', d.crud_delete, name='dashboard_delete'),
]