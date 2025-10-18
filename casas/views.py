

#-----------------------------------------
from django.shortcuts import render
from casas.models import Casa
from django.http import JsonResponse
#------------------------------------------


#-----------------------------------------
# finalmente, los decoradores
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from casas.serializers import CasaSerializer
#------------------------------------------



def obtener_casas(request):
    casas = Casa.objects.all()
    datos = {
        "casas": [
            {
                "ID": casa.id,
                "Ubicacion": casa.ubicacion,
                "Dormitorios": casa.dormitorios,
                "Superficie": casa.superficie,
                "Cantidad Disponible": casa.cantidad,
                "Precio": casa.precio,
            }
            for casa in casas
        ]
    }

    return JsonResponse(datos)



#-----------------------------------------------------------
# DECLARA QUE LA PETICION DEBE SER GET O POSRT PARA ACCEDER
@api_view(['GET', 'POST'])
def casas_list(request):
    
    #------------------------------------------
    # PARA RECUPERAR TODOS LOS REGISTROS
    if request.method == 'GET':
        tel = Casa.objects.all()
        ser = CasaSerializer(tel, many=True)
        return Response(ser.data)
    #------------------------------------------


    #------------------------------------------
    # PARA AGREGAR REGISTROS NUEVOS
    if request.method == 'POST':
        
        # request.data SON LOS DATOS QUE LLEGAN PARA SER INSERTADOS
        ser = CasaSerializer(data = request.data) 
        if ser.is_valid():
            ser.save()
            
            # RESPUESTA EN CASO DE ACCION INCORRECTA
            return Response(ser.data, status=status.HTTP_201_CREATED)
        
        else:
            
            # RESPUESTA EN CASO DE QUE FALLE LA INSERCION
            return Response(ser.errores, status=status.HTTP_400_BAD_REQUEST)
    #------------------------------------------
    
    
#FIN DE FUNCION
#-----------------------------------------------------------



#-----------------------------------------------------------

@api_view(['GET', 'PUT', 'DELETE'])
def casas_detail(request, id):

    try:
        tel = Casa.objects.get(id=id)

    except:
        return Response(status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'GET':
        ser = CasaSerializer(tel)
        return Response(ser.data)

    if request.method == 'PUT':
        ser = CasaSerializer(tel, data=request.data)
        if ser.is_valid():
            ser.save()
            return Response(ser.data, status=status.HTTP_201_CREATED)
        else:
            return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'DELETE':
        tel.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

#-----------------------------------------------------------