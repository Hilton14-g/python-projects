import random
import string
import secrets

class GeneradorContraseñas:
    def __init__(self):
        self.caracteres = {
            'mayusculas': string.ascii_uppercase,
            'minusculas': string.ascii_lowercase,
            'numeros': string.digits,
            'especiales': '!@#$%^&*()_+-=[]{}|;:,.<>?'
        }
        
    def mostrar_menu(self):
        print("\n" + "="*60)
        print("     🔐 GENERADOR DE CONTRASEÑAS SEGURAS 🔐")
        print("="*60)
        print("Opciones:")
        print("1. Generar contraseña simple (8 caracteres)")
        print("2. Generar contraseña estándar (12 caracteres)")
        print("3. Generar contraseña fuerte (16 caracteres)")
        print("4. Generar contraseña personalizada")
        print("5. Generar múltiples contraseñas")
        print("6. Ver información de seguridad")
        print("7. Salir")
        print("-"*60)
        
    def generar_contraseña(self, longitud, incluir_mayusculas=True, 
                          incluir_minusculas=True, incluir_numeros=True, 
                          incluir_especiales=True):
        """
        Genera una contraseña segura usando secrets para mayor seguridad criptográfica
        """
        caracteres_disponibles = ""
        
        if incluir_mayusculas:
            caracteres_disponibles += self.caracteres['mayusculas']
        if incluir_minusculas:
            caracteres_disponibles += self.caracteres['minusculas']
        if incluir_numeros:
            caracteres_disponibles += self.caracteres['numeros']
        if incluir_especiales:
            caracteres_disponibles += self.caracteres['especiales']
            
        if not caracteres_disponibles:
            raise ValueError("Debes seleccionar al menos un tipo de carácter")
            
        # Generar contraseña usando secrets (más seguro que random)
        contraseña = ''.join(secrets.choice(caracteres_disponibles) 
                           for _ in range(longitud))
        
        return contraseña
        
    def verificar_seguridad(self, contraseña):
        """
        Verifica la seguridad de una contraseña
        """
        puntuacion = 0
        sugerencias = []
        
        # Longitud
        if len(contraseña) >= 8:
            puntuacion += 1
        else:
            sugerencias.append("Usa al menos 8 caracteres")
            
        if len(contraseña) >= 12:
            puntuacion += 1
        else:
            sugerencias.append("Considera usar 12+ caracteres para mayor seguridad")
            
        # Mayúsculas
        if any(c.isupper() for c in contraseña):
            puntuacion += 1
        else:
            sugerencias.append("Añade letras mayúsculas")
            
        # Minúsculas
        if any(c.islower() for c in contraseña):
            puntuacion += 1
        else:
            sugerencias.append("Añade letras minúsculas")
            
        # Números
        if any(c.isdigit() for c in contraseña):
            puntuacion += 1
        else:
            sugerencias.append("Añade números")
            
        # Caracteres especiales
        if any(c in self.caracteres['especiales'] for c in contraseña):
            puntuacion += 1
        else:
            sugerencias.append("Añade caracteres especiales")
            
        # Calcular nivel de seguridad
        if puntuacion >= 5:
            nivel = "🟢 MUY SEGURA"
        elif puntuacion >= 4:
            nivel = "🟡 SEGURA"
        elif puntuacion >= 3:
            nivel = "🟠 MEDIA"
        else:
            nivel = "🔴 DÉBIL"
            
        return nivel, puntuacion, sugerencias
        
    def mostrar_info_seguridad(self):
        print("\n" + "="*60)
        print("        📋 INFORMACIÓN DE SEGURIDAD")
        print("="*60)
        print("🔍 CARACTERÍSTICAS DE UNA CONTRASEÑA SEGURA:")
        print("• Longitud mínima de 12 caracteres")
        print("• Combinación de mayúsculas y minúsculas")
        print("• Incluir números")
        print("• Usar caracteres especiales (!@#$%^&*)")
        print("• Evitar información personal (nombres, fechas)")
        print("• No usar palabras comunes del diccionario")
        print()
        print("⚠️  ADVERTENCIAS:")
        print("• Nunca compartas tus contraseñas")
        print("• Usa contraseñas diferentes para cada servicio")
        print("• Considera usar un gestor de contraseñas")
        print("• Cambia las contraseñas regularmente")
        print()
        print("🛡️  NIVELES DE SEGURIDAD:")
        print("• 🟢 MUY SEGURA: 5-6 puntos - Excelente protección")
        print("• 🟡 SEGURA: 4 puntos - Buena protección")
        print("• 🟠 MEDIA: 3 puntos - Protección básica")
        print("• 🔴 DÉBIL: 0-2 puntos - Necesita mejora")
        print("="*60)
        input("Presiona Enter para continuar...")
        
    def generar_contraseña_personalizada(self):
        print("\n" + "-"*40)
        print("🔧 CONFIGURACIÓN PERSONALIZADA")
        print("-"*40)
        
        try:
            longitud = int(input("Longitud de la contraseña (8-32): "))
            if longitud < 8 or longitud > 32:
                print("❌ La longitud debe estar entre 8 y 32 caracteres")
                return None
                
            print("\nSelecciona los tipos de caracteres:")
            incluir_mayusculas = input("¿Incluir mayúsculas? (s/n): ").lower() == 's'
            incluir_minusculas = input("¿Incluir minúsculas? (s/n): ").lower() == 's'
            incluir_numeros = input("¿Incluir números? (s/n): ").lower() == 's'
            incluir_especiales = input("¿Incluir caracteres especiales? (s/n): ").lower() == 's'
            
            contraseña = self.generar_contraseña(
                longitud, incluir_mayusculas, 
                incluir_minusculas, incluir_numeros, 
                incluir_especiales
            )
            
            return contraseña
            
        except ValueError:
            print("❌ Por favor ingresa un número válido")
            return None
            
    def generar_múltiples_contraseñas(self):
        print("\n" + "-"*40)
        print("🔄 GENERAR MÚLTIPLES CONTRASEÑAS")
        print("-"*40)
        
        try:
            cantidad = int(input("¿Cuántas contraseñas generar? (1-10): "))
            if cantidad < 1 or cantidad > 10:
                print("❌ La cantidad debe estar entre 1 y 10")
                return
                
            longitud = int(input("Longitud de cada contraseña (8-32): "))
            if longitud < 8 or longitud > 32:
                print("❌ La longitud debe estar entre 8 y 32 caracteres")
                return
                
            print(f"\n🔐 Generando {cantidad} contraseñas de {longitud} caracteres:")
            print("-"*50)
            
            for i in range(cantidad):
                contraseña = self.generar_contraseña(longitud)
                nivel, puntuacion, _ = self.verificar_seguridad(contraseña)
                print(f"{i+1}. {contraseña} - {nivel}")
                
        except ValueError:
            print("❌ Por favor ingresa números válidos")
            
    def ejecutar(self):
        print("🔐 ¡Bienvenido al Generador de Contraseñas Seguras!")
        print("Crea contraseñas fuertes y seguras para proteger tus cuentas.")
        
        while True:
            self.mostrar_menu()
            
            try:
                opcion = input("Selecciona una opción (1-7): ").strip()
                
                if opcion == "1":
                    # Contraseña simple
                    contraseña = self.generar_contraseña(8)
                    nivel, puntuacion, sugerencias = self.verificar_seguridad(contraseña)
                    
                    print(f"\n🔐 Contraseña generada: {contraseña}")
                    print(f"Nivel de seguridad: {nivel}")
                    
                    if sugerencias:
                        print("💡 Sugerencias:")
                        for sugerencia in sugerencias:
                            print(f"  • {sugerencia}")
                            
                elif opcion == "2":
                    # Contraseña estándar
                    contraseña = self.generar_contraseña(12)
                    nivel, puntuacion, sugerencias = self.verificar_seguridad(contraseña)
                    
                    print(f"\n🔐 Contraseña generada: {contraseña}")
                    print(f"Nivel de seguridad: {nivel}")
                    
                    if sugerencias:
                        print("💡 Sugerencias:")
                        for sugerencia in sugerencias:
                            print(f"  • {sugerencia}")
                            
                elif opcion == "3":
                    # Contraseña fuerte
                    contraseña = self.generar_contraseña(16)
                    nivel, puntuacion, sugerencias = self.verificar_seguridad(contraseña)
                    
                    print(f"\n🔐 Contraseña generada: {contraseña}")
                    print(f"Nivel de seguridad: {nivel}")
                    
                    if sugerencias:
                        print("💡 Sugerencias:")
                        for sugerencia in sugerencias:
                            print(f"  • {sugerencia}")
                            
                elif opcion == "4":
                    # Contraseña personalizada
                    contraseña = self.generar_contraseña_personalizada()
                    if contraseña:
                        nivel, puntuacion, sugerencias = self.verificar_seguridad(contraseña)
                        
                        print(f"\n🔐 Contraseña generada: {contraseña}")
                        print(f"Nivel de seguridad: {nivel}")
                        
                        if sugerencias:
                            print("💡 Sugerencias:")
                            for sugerencia in sugerencias:
                                print(f"  • {sugerencia}")
                                
                elif opcion == "5":
                    # Múltiples contraseñas
                    self.generar_múltiples_contraseñas()
                    
                elif opcion == "6":
                    # Información de seguridad
                    self.mostrar_info_seguridad()
                    
                elif opcion == "7":
                    print("\n👋 ¡Gracias por usar el generador de contraseñas!")
                    print("Recuerda mantener tus contraseñas seguras y privadas.")
                    break
                    
                else:
                    print("❌ Opción no válida. Intenta de nuevo.")
                    
            except KeyboardInterrupt:
                print("\n\n👋 ¡Hasta luego!")
                break
            except Exception as e:
                print(f"❌ Error: {e}")
                
            input("\nPresiona Enter para continuar...")

if __name__ == "__main__":
    generador = GeneradorContraseñas()
    generador.ejecutar()
