from django.shortcuts import render, get_object_or_404, redirect
from .models import Driver
from .serializers import DriverSerializer
from rest_framework.decorators import api_view


# Driver Create View ---------

@api_view(['GET','POST'])
def driver_create(request):
    if request.method == 'POST':
        serializer = DriverSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return redirect('driver_list')
        else:   
            print(serializer.errors)
        
    else:
        serializer = DriverSerializer()
        
    return render(request, 'driver/driver_form.html', {'serializer': serializer})

# Driver List View ---------

@api_view(['GET'])
def driver_list(request):
    drivers = Driver.objects.filter(is_delete=False)
    return render(request, 'driver/driver_list.html', {'drivers': drivers})

# Driver Update View ---------

@api_view(['GET', 'POST'])
def driver_update(request, pk):
    driver = get_object_or_404(Driver, pk=pk)
    if request.method == 'POST':
        serializer = DriverSerializer(driver, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return redirect('driver_list')
        else:
            print(serializer.errors)
    else:
        serializer = DriverSerializer(driver)
    return render(request, 'driver/driver_update.html', {'driver': driver})


# Driver Delete View ---------

@api_view(['POST'])
def driver_delete(request, pk):
    driver = get_object_or_404(Driver, pk=pk)
    driver.is_delete = True
    driver.save()
    return redirect('driver_list')

# Driver Detail View ---------

@api_view(['GET'])
def driver_detail(request, pk): 
    driver = get_object_or_404(Driver, pk=pk)
    return render(request, 'driver/index.html', {'driver': driver})