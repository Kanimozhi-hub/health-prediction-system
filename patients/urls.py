from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (PatientViewSet,login_view,logout_view,dashboard,patient_list,patient_add,patient_edit,patient_delete,)


# DRF Router

router = DefaultRouter()

router.register(r'api/patients', PatientViewSet, basename='patient')



urlpatterns = [

    # Authentication
    path('', login_view, name='login'),

    path('logout/', logout_view, name='logout'),

    # Dashboard
    path('dashboard/', dashboard, name='dashboard'),

    # Patient CRUD Pages
    path('patients/', patient_list, name='patient_list'),
    path('patients/add/', patient_add, name='patient_add'),
    path('patients/edit/<int:pk>/', patient_edit, name='patient_edit'),
    path('patients/delete/<int:pk>/', patient_delete, name='patient_delete'),

    # DRF API Routes
    path('', include(router.urls)),
]