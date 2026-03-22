def calculadora_propina():
    """
    Calculadora de propina simple y funcional en español.
    Permite calcular la propina y el total a pagar.
    """
    
    print("=" * 40)
    print("    CALCULADORA DE PROPINA")
    print("=" * 40)
    
    try:
        # Solicitar el monto total de la cuenta
        monto_cuenta = float(input("Ingrese el monto total de la cuenta: $"))
        
        if monto_cuenta <= 0:
            print("Error: El monto debe ser mayor a cero.")
            return
        
        # Solicitar el porcentaje de propina
        print("\nOpciones de propina:")
        print("1. 10% - Servicio regular")
        print("2. 15% - Servicio bueno")
        print("3. 20% - Servicio excelente")
        print("4. Personalizado")
        
        opcion = input("\nSeleccione una opción (1-4): ")
        
        # Determinar el porcentaje de propina
        if opcion == "1":
            porcentaje_propina = 10
        elif opcion == "2":
            porcentaje_propina = 15
        elif opcion == "3":
            porcentaje_propina = 20
        elif opcion == "4":
            try:
                porcentaje_propina = float(input("Ingrese el porcentaje de propina: "))
                if porcentaje_propina < 0:
                    print("Error: El porcentaje no puede ser negativo.")
                    return
            except ValueError:
                print("Error: Ingrese un número válido.")
                return
        else:
            print("Error: Opción no válida.")
            return
        
        # Solicitar número de personas (opcional)
        dividir_cuenta = input("\n¿Desea dividir la cuenta entre varias personas? (s/n): ").lower()
        
        if dividir_cuenta == "s":
            try:
                num_personas = int(input("Número de personas: "))
                if num_personas <= 0:
                    print("Error: El número de personas debe ser mayor a cero.")
                    return
            except ValueError:
                print("Error: Ingrese un número válido.")
                return
        else:
            num_personas = 1
        
        # Calcular propina y totales
        propina = monto_cuenta * (porcentaje_propina / 100)
        total_con_propina = monto_cuenta + propina
        monto_por_persona = total_con_propina / num_personas
        
        # Mostrar resultados
        print("\n" + "=" * 40)
        print("           RESUMEN")
        print("=" * 40)
        print(f"Monto original: ${monto_cuenta:.2f}")
        print(f"Porcentaje propina: {porcentaje_propina}%")
        print(f"Monto propina: ${propina:.2f}")
        print(f"Total con propina: ${total_con_propina:.2f}")
        
        if num_personas > 1:
            print(f"Número de personas: {num_personas}")
            print(f"Monto por persona: ${monto_por_persona:.2f}")
        
        print("=" * 40)
        
        # Preguntar si desea hacer otro cálculo
        otro_calculo = input("\n¿Desea hacer otro cálculo? (s/n): ").lower()
        if otro_calculo == "s":
            print("\n")
            calculadora_propina()
        else:
            print("\n¡Gracias por usar la calculadora de propina!")
            
    except ValueError:
        print("Error: Ingrese un número válido para el monto.")
    except KeyboardInterrupt:
        print("\n\nPrograma interrumpido. ¡Hasta luego!")
    except Exception as e:
        print(f"\nError inesperado: {e}")

if __name__ == "__main__":
    calculadora_propina()
