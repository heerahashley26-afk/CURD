
from django.shortcuts import render

def churn_rate(request):
    l = float(request.POST.get('lost', '0'))
    i = float(request.POST.get('initial', '0'))

    churnrate = 0

    if request.method == 'POST' and i != 0:
        churnrate = (l / i) * 100

    print("Customerslost =", l)
    print("InitialCustomers =", i)
    print("ChurnRate =", churnrate)

    return render(
        request,
        'mathapp/math.html',
        {'l': l, 'i': i, 'churnrate': churnrate}
    )
