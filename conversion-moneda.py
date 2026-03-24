# Paso 1 : Definir el valor actual del Euro y Dolar con respecto al Peso Mexicano
    
tipo_cambio_eur_a_mxn = 23.70
tipo_cambio_usd_a_mxn = 20.50

# Paso 2 : Solicitar al usuario el tipo de conversion (Euro a Mex o Dolar a Mex)
    
tipo_de_conversion = input("Ingrese el tipo de conversion (EUR/USD): ")



# Paso 3 : Solicitar al usuario el monto a convertir
    
monto_a_convertir = float(input("Ingrese el monto a convertir: "))


# Paso 4 : Realizar la conversion utilizando el tipo de cambio correspondiente
if tipo_de_conversion.upper() == "EUR":
    resultado = monto_a_convertir * tipo_cambio_eur_a_mxn
    print("El resutlaod de la conversion es:", resultado)
elif tipo_de_conversion.upper() == "USD" :
    resultado = monto_a_convertir * tipo_cambio_usd_a_mxn
    print("El resultado de la conversion es:", resultado)
else:
    print("Tipo de conversion no valido. Por favor ingrese EUR o USD.")