from django.shortcuts import render

def home(request):
    return render(request, 'index.html')
from django.shortcuts import render

def home(request):
    result = None

    if request.method == "POST":
        rent = int(request.POST.get("rent"))
        people = int(request.POST.get("people"))
        food = int(request.POST.get("food"))
        electricity_units = int(request.POST.get("electricity_units"))
        unit_charge = int(request.POST.get("unit_charge"))

        total_bill = electricity_units * unit_charge
        total_expense = rent + food + total_bill

        result = total_expense / people

    return render(request, "index.html", {"result": result})