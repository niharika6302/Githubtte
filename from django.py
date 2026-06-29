 from django.shortcuts import render 
from django.contrib import messages 
from .models import Register 
import pandas as pd 
from sklearn.model_selection import train_test_split 
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error 
from sklearn.ensemble import RandomForestRegressor 
from xgboost import XGBRegressor 
from sklearn.linear_model import LinearRegression
# Create your views here. 
def index(request):
return render(request, 'index.html')
def about(request):
return render(request, 'about.html')
def register(request):
if request.method == "POST":
name = request.POST.get('name')
email = request.POST.get('email')
password = request.POST.get('password')
confirm_password = request.POST.get('confirm_password')
address = request.POST.get('address')
print(name, email, password, confirm_password, address)
if password == confirm_password:
if Register.objects.filter(email=email).exists():
messages.error(request, f"Your Email Id already Exists, Try another")
return render(request, 'register.html')
else: 
query = Register(name=name, email=email, password=password, address=address)
query.save()
messages.success(request, f"your Registered Successfully")
return render(request, 'login.html')
else:
messages.error(request, f"Your Password and Confirm Password doesn't matched, Try Again")
return render(request, 'register.html')
return render(request, 'register.html')
def login(request):
if request.method == "POST":
email = request.POST.get('email')
password = request.POST.get('password')
user = Register.objects.filter(email=email).first()
if user:
if user.password == password:
return render(request, 'home.html')
else:
messages.error(request, f"Your password Invalid, Try again")
return render(request, 'login.html')
else:
messages.error(request, f"Your email Id does not exists, Go Register")
return render(request, 'register.html')
return render(request, 'login.html')
def home(request):
return render(request, 'home.html')
df = pd.read_csv('app/meteorological_dataset.csv')
df = df.drop('Unnamed: 0', axis=1)
df = df.drop('Date', axis=1)
x = df.drop('Snowpack_cm', axis=1)
y = df['Snowpack_cm']
x_train, x_test, y_train, y_test = train_test_split(x,y,test_size=0.2,random_state=42) 
def model(request):
if request.method == "POST":
algo = request.POST.get('algo')
if algo == '1':
rf = RandomForestRegressor(random_state=42)
rf.fit(x_train, y_train)
pred = rf.predict(x_train)
acc_rf = r2_score(y_train, pred)
msg = f"R2 Score of Random Forest Regressor : {acc_rf}"return render(request, 'model.html', {'msg':msg})
elif algo == '2':
xgb = XGBRegressor(random_state=42, verbosity=0)
xgb.fit(x_train, y_train)
pred = xgb.predict(x_train)
acc_xgb = r2_score(y_train, pred)
msg = f"R2 Score of XGBoostRegressor : {acc_xgb}"
return render(request, 'model.html', {'msg':msg})
elif algo == '3':
lr = LinearRegression()
lr.fit(x_train, y_train)
pred = lr.predict(x_train)
acc_lr = r2_score(y_train, pred)
msg = f"R2 Score of Linear Regression : {acc_lr}"
return render(request, 'model.html', {'msg':msg})
return render(request, 'model.html') 
def prediction(request):
msg = None
if request.method == 'POST':
num1 = request.POST.get('num1')
num2 = request.POST.get('num2')
num3 = request.POST.get('num3')
num4 = request.POST.get('num4')
num5 = request.POST.get('num5')
num6 = request.POST.get('num6')
num7 = request.POST.get('num7')
num8 = request.POST.get('num8')
input = [[num1, num2, num3, num4, num5, num6, num7, num8]]
rf = RandomForestRegressor(random_state=42)
rf.fit(x_train, y_train)
result = rf.predict(input)
msg = f"Prediction of Snowpack is {round(result[0], 4)} cm"
return render(request, 'prediction.html', {'msg':msg})
manage.py
#p!/usr/bin/env python"""Django's command-line utility for administrative tasks."""
import os
import sys
def main():
"""Run administrative tasks."""
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project.settings')
try:
from django.core.management import execute_from_command_line
except ImportError as exc:
raise ImportError(
"Couldn't import Django. Are you sure it's installed and "
"available on your PYTHONPATH environment variable? Did you "
"forget to activate a virtual environment?"
) from exc
execute_from_command_line(sys.argv)
if _name_ == '_main_':
main()
urls.py:
from django.urls import path
from . import views
urlpatterns = [
path('', views.index, name='index'),
path('about', views.about, name='about'),
path('register', views.register, name='register'),
path('login', views.login, name='login'),
path('home', views.home, name='home'),
path('model', views.model, name='model'),
path('prediction', views.prediction, name='prediction'),
]
Models.py:
from django.db import models
# Create your models here.
class Register(models.Model):
name = models.CharField(max_length=100)
email = models.EmailField(max_length=100)
password = models.CharField(max_length=100)
address = models.CharField(max_length=100)
def _str_(self):
return self.name