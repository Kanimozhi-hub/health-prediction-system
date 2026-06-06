from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from rest_framework import viewsets

from .models import Patient
from .serializers import PatientSerializer

# DRF CRUD API


class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all().order_by('-id')
    serializer_class = PatientSerializer

    def perform_create(self, serializer):

        glucose = float(
            self.request.data.get('glucose', 0)
        )

        cholesterol = float(
            self.request.data.get('cholesterol', 0)
        )

        remark = generate_health_remark(
            glucose,
            cholesterol
        )

        serializer.save(
            remarks=remark
        )

    def perform_update(self, serializer):

        glucose = float(
            self.request.data.get('glucose', 0)
        )

        cholesterol = float(
            self.request.data.get('cholesterol', 0)
        )

        remark = generate_health_remark(
            glucose,
            cholesterol
        )

        serializer.save(
            remarks=remark
        )


# =====================================
# HEALTH PREDICTION LOGIC
# =====================================

def generate_health_remark(
    glucose,
    cholesterol
):

    if glucose > 140 and cholesterol > 240:
        return (
            "High Diabetes and Heart Disease Risk"
        )

    elif glucose > 140:
        return (
            "Possible Diabetes Risk"
        )

    elif cholesterol > 240:
        return (
            "High Cholesterol Risk"
        )

    else:
        return (
            "Healthy Range"
        )


# =====================================
# LOGIN
# =====================================

def login_view(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':

        username = request.POST.get(
            'username'
        )

        password = request.POST.get(
            'password'
        )

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(
                request,
                user
            )

            return redirect(
                'dashboard'
            )

        messages.error(
            request,
            'Invalid username or password'
        )

    return render(
        request,
        'patients/login.html'
    )


# =====================================
# LOGOUT
# =====================================

def logout_view(request):

    logout(request)

    return redirect('login')


# =====================================
# DASHBOARD
# =====================================

@login_required
def dashboard(request):

    total_patients = Patient.objects.count()

    high_risk_patients = Patient.objects.filter(
        remarks__icontains='High'
    ).count()

    context = {
        'total_patients': total_patients,
        'high_risk_patients': high_risk_patients
    }

    return render(
        request,
        'patients/dashboard.html',
        context
    )

# =====================================
# PATIENT LIST
# =====================================

@login_required
def patient_list(request):

    patients = (
        Patient.objects.all()
        .order_by('-id')
    )

    context = {

        'patients':
        patients

    }

    return render(
        request,
        'patients/patient_list.html',
        context
    )


# =====================================
# ADD PATIENT
# =====================================

@login_required
def patient_add(request):

    if request.method == 'POST':

        full_name = request.POST.get(
            'full_name'
        )

        dob = request.POST.get(
            'dob'
        )

        email = request.POST.get(
            'email'
        )

        glucose = float(
            request.POST.get(
                'glucose'
            )
        )

        haemoglobin = float(
            request.POST.get(
                'haemoglobin'
            )
        )

        cholesterol = float(
            request.POST.get(
                'cholesterol'
            )
        )

        remarks = generate_health_remark(
            glucose,
            cholesterol
        )

        Patient.objects.create(
            full_name=full_name,
            dob=dob,
            email=email,
            glucose=glucose,
            haemoglobin=haemoglobin,
            cholesterol=cholesterol,
            remarks=remarks
        )

        messages.success(
            request,
            'Patient added successfully'
        )

        return redirect(
            'patient_list'
        )

    return render(
        request,
        'patients/patient_form.html'
    )


# =====================================
# EDIT PATIENT
# =====================================

@login_required
def patient_edit(
    request,
    pk
):

    patient = get_object_or_404(
        Patient,
        id=pk
    )

    if request.method == 'POST':

        patient.full_name = (
            request.POST.get(
                'full_name'
            )
        )

        patient.dob = (
            request.POST.get(
                'dob'
            )
        )

        patient.email = (
            request.POST.get(
                'email'
            )
        )

        patient.glucose = float(
            request.POST.get(
                'glucose'
            )
        )

        patient.haemoglobin = float(
            request.POST.get(
                'haemoglobin'
            )
        )

        patient.cholesterol = float(
            request.POST.get(
                'cholesterol'
            )
        )

        patient.remarks = (
            generate_health_remark(
                patient.glucose,
                patient.cholesterol
            )
        )

        patient.save()

        messages.success(
            request,
            'Patient updated successfully'
        )

        return redirect(
            'patient_list'
        )

    context = {

        'patient':
        patient

    }

    return render(
        request,
        'patients/patient_form.html',
        context
    )


# =====================================
# DELETE PATIENT
# =====================================

@login_required
def patient_delete(
    request,
    pk
):

    patient = get_object_or_404(
        Patient,
        id=pk
    )

    patient.delete()

    messages.success(
        request,
        'Patient deleted successfully'
    )

    return redirect(
        'patient_list'
    )
