#Paso 1: Definir el valor actual del EUR y USD respecto a ARS

tipo_cambio_eur_a_ars = 23.70 #En un caso más realista, se consumiría el tipo de cambio de una API o BD.
tipo_cambio_usd_a_ars = 20.75 #En un caso más realista, se consumiría el tipo de cambio de una API o BD.


#Paso 2: Solicitar al usuario el tipo de conversión (EUR a ARS // USD a ARS)

tipo_conversion = input("Ingresá la moneda de origen para la conversión (EUR o USD): ")


#Paso 3: Solicitar al usuario el monto a convertir

monto_a_convertir = float(input("Ingresá el monto a convertir: "))


#Paso 4: Realizar la conversión utilizando el tipo de cambio correspondiente
#Paso 5: Mostrar el resultado de la conversión al usuario

if tipo_conversion.upper() == "EUR":
    resultado = monto_a_convertir * tipo_cambio_eur_a_ars
    print("El resultado de la conversión de EUR a ARS es:", resultado)
elif tipo_conversion.upper() == "USD":
    resultado = monto_a_convertir * tipo_cambio_usd_a_ars
    print("El resultado de la conversión de USD a ARS  es:", resultado)
else:
    print("No está disponible este tipo de conversión.")