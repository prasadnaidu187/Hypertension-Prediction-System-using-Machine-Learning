from django.shortcuts import render
from .forms import HypertensionForm
from model.predictor import predict_hypertension
from django.shortcuts import render
import random
from .models import Prediction
def home(request):

    result = None
    probability = None

    if request.method == "POST":

        form = HypertensionForm(request.POST)

        if form.is_valid():

            result, probability = predict_hypertension(
                form.cleaned_data['age'],
                form.cleaned_data['gender'],
                form.cleaned_data['bmi'],
                form.cleaned_data['systolic_bp'],
                form.cleaned_data['diastolic_bp'],
                form.cleaned_data['cholesterol'],
                form.cleaned_data['smoking'],
                form.cleaned_data['physical_activity']
            )

    else:
        form = HypertensionForm()

    return render(request,"predictor_app/home.html",
                  {"form":form,"result":result,"probability":probability})
def dashboard(request):

    high = Prediction.objects.filter(result__icontains="High").count()
    low = Prediction.objects.filter(result__icontains="Low").count()

    predictions = Prediction.objects.all().order_by("-created_at")[:10]

    context = {
        "high": high,
        "low": low,
        "predictions": predictions
    }

    return render(request,"predictor_app/dashboard.html",context)
def home(request):

    result = None
    probability = None

    if request.method == "POST":

        form = HypertensionForm(request.POST)

        if form.is_valid():

            age = form.cleaned_data['age']
            gender = form.cleaned_data['gender']
            bmi = form.cleaned_data['bmi']
            systolic_bp = form.cleaned_data['systolic_bp']
            diastolic_bp = form.cleaned_data['diastolic_bp']
            cholesterol = form.cleaned_data['cholesterol']
            smoking = form.cleaned_data['smoking']
            physical_activity = form.cleaned_data['physical_activity']

            result, probability = predict_hypertension(
                age, gender, bmi, systolic_bp,
                diastolic_bp, cholesterol,
                smoking, physical_activity
            )

            Prediction.objects.create(
                age=age,
                gender=gender,
                bmi=bmi,
                systolic_bp=systolic_bp,
                diastolic_bp=diastolic_bp,
                cholesterol=cholesterol,
                smoking=smoking,
                physical_activity=physical_activity,
                result=result,
                probability=probability
            )

    else:
        form = HypertensionForm()

    return render(request,"predictor_app/home.html",
    {"form":form,"result":result,"probability":probability})
