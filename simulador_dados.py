import random
import time
from collections import Counter

class SimuladorDados:
    def __init__(self):
        self.historial_lanzamientos = []
        self.estadisticas = {
            'total_lanzamientos': 0,
            'suma_total': 0,
            'frecuencia_numeros': Counter(),
            'rachas_seis': 0,
            'racha_actual_seis': 0
        }
        
    def mostrar_menu(self):
        print("\n" + "="*60)
        print("     🎲 SIMULADOR DE LANZAMIENTO DE DADOS 🎲")
        print("="*60)
        print(f"📊 Total de lanzamientos: {self.estadisticas['total_lanzamientos']}")
        print(f"🎯 Promedio: {self.calcular_promedio():.2f}")
        print(f"🔥 Mayor racha de 6s: {self.estadisticas['rachas_seis']}")
        print("-"*60)
        print("Opciones:")
        print("1. 🎲 Lanzar un dado (6 caras)")
        print("2. 🎲🎲 Lanzar dos dados")
        print("3. 🎲🎲🎲 Lanzar múltiples dados")
        print("4. 🎯 Simular múltiples lanzamientos")
        print("5. 📊 Ver estadísticas detalladas")
        print("6. 📈 Ver frecuencia de números")
        print("7. 🎮 Juego de suma objetivo")
        print("8. 🔄 Reiniciar estadísticas")
        print("9. 🚪 Salir")
        print("-"*60)
        
    def calcular_promedio(self):
        if self.estadisticas['total_lanzamientos'] == 0:
            return 0
        return self.estadisticas['suma_total'] / self.estadisticas['total_lanzamientos']
        
    def lanzar_dado(self, caras=6):
        """Simula el lanzamiento de un dado"""
        return random.randint(1, caras)
        
    def lanzar_un_dado(self):
        print("\n" + "-"*40)
        print("🎲 LANZAR UN DADO")
        print("-"*40)
        
        print("🎲 Lanzando el dado...")
        time.sleep(1)
        
        # Animación de lanzamiento
        for _ in range(3):
            numero_animacion = random.randint(1, 6)
            print(f"🎲 {numero_animacion}")
            time.sleep(0.3)
        
        resultado = self.lanzar_dado()
        
        # Mostrar resultado con arte ASCII
        self.mostrar_dado_ascii(resultado)
        
        print(f"\n✅ Resultado: {resultado}")
        
        # Actualizar estadísticas
        self.registrar_lanzamiento(resultado)
        
        # Mensaje especial si es 6
        if resultado == 6:
            print("🔥 ¡EXCELENTE! ¡Sacaste el máximo!")
        elif resultado == 1:
            print("😅 ¡Mala suerte! El mínimo posible")
        else:
            print(f"👍 Buen resultado: {resultado}")
            
    def mostrar_dado_ascii(self, numero):
        """Muestra una representación ASCII del dado"""
        dados = {
            1: [
                "┌─────┐",
                "│     │",
                "│  ●  │",
                "│     │",
                "└─────┘"
            ],
            2: [
                "┌─────┐",
                "│ ●   │",
                "│     │",
                "│   ● │",
                "└─────┘"
            ],
            3: [
                "┌─────┐",
                "│ ●   │",
                "│  ●  │",
                "│   ● │",
                "└─────┘"
            ],
            4: [
                "┌─────┐",
                "│ ● ● │",
                "│     │",
                "│ ● ● │",
                "└─────┘"
            ],
            5: [
                "┌─────┐",
                "│ ● ● │",
                "│  ●  │",
                "│ ● ● │",
                "└─────┘"
            ],
            6: [
                "┌─────┐",
                "│ ● ● │",
                "│ ● ● │",
                "│ ● ● │",
                "└─────┘"
            ]
        }
        
        for linea in dados[numero]:
            print(linea)
            
    def lanzar_dos_dados(self):
        print("\n" + "-"*40)
        print("🎲🎲 LANZAR DOS DADOS")
        print("-"*40)
        
        print("🎲🎲 Lanzando los dados...")
        time.sleep(1)
        
        # Animación
        for _ in range(3):
            anim1 = random.randint(1, 6)
            anim2 = random.randint(1, 6)
            print(f"🎲 {anim1} 🎲 {anim2}")
            time.sleep(0.3)
        
        dado1 = self.lanzar_dado()
        dado2 = self.lanzar_dado()
        suma = dado1 + dado2
        
        print(f"\n🎲 Dado 1: {dado1}")
        self.mostrar_dado_ascii(dado1)
        
        print(f"\n🎲 Dado 2: {dado2}")
        self.mostrar_dado_ascii(dado2)
        
        print(f"\n✅ Suma total: {suma}")
        
        # Registrar ambos dados
        self.registrar_lanzamiento(dado1)
        self.registrar_lanzamiento(dado2)
        
        # Mensajes especiales
        if suma == 12:
            print("🎊 ¡DOBLE SEIS! ¡El máximo posible!")
        elif suma == 2:
            print("😭 ¡DOBLE UNO! ¡El mínimo posible!")
        elif dado1 == dado2:
            print(f"🎯 ¡PAREJA! ¡Sacaste doble {dado1}!")
        elif suma == 7:
            print("🍀 ¡SIETE! ¡El número de la suerte!")
        else:
            print(f"👍 Buena suma: {suma}")
            
    def lanzar_multiples_dados(self):
        print("\n" + "-"*40)
        print("🎲🎲🎲 LANZAR MÚLTIPLES DADOS")
        print("-"*40)
        
        try:
            cantidad = int(input("¿Cuántos dados quieres lanzar? (1-10): "))
            if cantidad < 1 or cantidad > 10:
                print("❌ La cantidad debe estar entre 1 y 10")
                return
                
            caras = int(input("¿Cuántas caras tienen los dados? (4, 6, 8, 10, 12, 20): "))
            if caras not in [4, 6, 8, 10, 12, 20]:
                print("❌ Número de caras no válido")
                return
                
        except ValueError:
            print("❌ Por favor ingresa números válidos")
            return
            
        print(f"\n🎲 Lanzando {cantidad} dados de {caras} caras...")
        time.sleep(1)
        
        resultados = []
        for i in range(cantidad):
            resultado = self.lanzar_dado(caras)
            resultados.append(resultado)
            print(f"Dado {i+1}: 🎲 {resultado}")
            time.sleep(0.5)
            
        suma_total = sum(resultados)
        promedio = suma_total / cantidad
        
        print(f"\n📊 Resultados: {resultados}")
        print(f"📈 Suma total: {suma_total}")
        print(f"📊 Promedio: {promedio:.2f}")
        print(f"🔢 Máximo: {max(resultados)}")
        print(f"🔢 Mínimo: {min(resultados)}")
        
        # Registrar resultados (solo si son de 6 caras para mantener estadísticas consistentes)
        if caras == 6:
            for resultado in resultados:
                self.registrar_lanzamiento(resultado)
        else:
            print("ℹ️  Los dados de diferente número de caras no se registran en las estadísticas principales")
            
    def simular_multiples_lanzamientos(self):
        print("\n" + "-"*40)
        print("🎯 SIMULACIÓN MÚLTIPLE")
        print("-"*40)
        
        try:
            cantidad = int(input("¿Cuántos lanzamientos simular? (10-1000): "))
            if cantidad < 10 or cantidad > 1000:
                print("❌ La cantidad debe estar entre 10 y 1000")
                return
                
        except ValueError:
            print("❌ Por favor ingresa un número válido")
            return
            
        print(f"\n🎯 Simulando {cantidad} lanzamientos...")
        
        resultados = []
        for i in range(cantidad):
            resultado = self.lanzar_dado()
            resultados.append(resultado)
            self.registrar_lanzamiento(resultado)
            
            # Mostrar progreso
            if (i + 1) % 100 == 0:
                print(f"Progreso: {i + 1}/{cantidad}")
                
        # Análisis de resultados
        frecuencia = Counter(resultados)
        promedio = sum(resultados) / len(resultados)
        
        print(f"\n📊 RESULTADOS DE LA SIMULACIÓN:")
        print(f"📈 Total lanzamientos: {cantidad}")
        print(f"📊 Promedio: {promedio:.2f}")
        print(f"🔢 Mínimo: {min(resultados)}")
        print(f"🔢 Máximo: {max(resultados)}")
        
        print(f"\n📈 FRECUENCIA DE NÚMEROS:")
        for numero in sorted(frecuencia.keys()):
            porcentaje = (frecuencia[numero] / cantidad) * 100
            barra = "█" * int(porcentaje / 2)  # Barra visual
            print(f"🎲 {numero}: {frecuencia[numero]:4d} ({porcentaje:5.1f}%) {barra}")
            
    def registrar_lanzamiento(self, resultado):
        """Registra un lanzamiento en las estadísticas"""
        self.historial_lanzamientos.append(resultado)
        self.estadisticas['total_lanzamientos'] += 1
        self.estadisticas['suma_total'] += resultado
        self.estadisticas['frecuencia_numeros'][resultado] += 1
        
        # Actualizar racha de 6s
        if resultado == 6:
            self.estadisticas['racha_actual_seis'] += 1
            if self.estadisticas['racha_actual_seis'] > self.estadisticas['rachas_seis']:
                self.estadisticas['rachas_seis'] = self.estadisticas['racha_actual_seis']
        else:
            self.estadisticas['racha_actual_seis'] = 0
            
    def ver_estadisticas_detalles(self):
        print("\n" + "-"*50)
        print("📊 ESTADÍSTICAS DETALLADAS")
        print("-"*50)
        
        if self.estadisticas['total_lanzamientos'] == 0:
            print("No hay datos estadísticos disponibles")
            return
            
        promedio = self.calcular_promedio()
        
        print(f"📈 Total de lanzamientos: {self.estadisticas['total_lanzamientos']}")
        print(f"📊 Suma total: {self.estadisticas['suma_total']}")
        print(f"📈 Promedio: {promedio:.2f}")
        print(f"🔥 Mayor racha de 6s: {self.estadisticas['rachas_seis']}")
        print(f"🔥 Racha actual de 6s: {self.estadisticas['racha_actual_seis']}")
        
        # Análisis de distribución
        print(f"\n📈 ANÁLISIS DE DISTRIBUCIÓN:")
        for numero in range(1, 7):
            frecuencia = self.estadisticas['frecuencia_numeros'][numero]
            if self.estadisticas['total_lanzamientos'] > 0:
                porcentaje = (frecuencia / self.estadisticas['total_lanzamientos']) * 100
                teorico = 16.67  # 1/6 = 16.67%
                diferencia = porcentaje - teorico
                print(f"🎲 {numero}: {frecuencia:4d} veces ({porcentaje:5.1f}%) "
                      f"[{'+' if diferencia > 0 else ''}{diferencia:+.1f}% vs teórico]")
                      
    def ver_frecuencia_visual(self):
        print("\n" + "-"*50)
        print("📈 FRECUENCIA VISUAL DE NÚMEROS")
        print("-"*50)
        
        if self.estadisticas['total_lanzamientos'] == 0:
            print("No hay datos para mostrar")
            return
            
        max_frecuencia = max(self.estadisticas['frecuencia_numeros'].values())
        
        for numero in range(1, 7):
            frecuencia = self.estadisticas['frecuencia_numeros'][numero]
            if max_frecuencia > 0:
                longitud_barra = int((frecuencia / max_frecuencia) * 30)
                barra = "█" * longitud_barra
                porcentaje = (frecuencia / self.estadisticas['total_lanzamientos']) * 100
                print(f"🎲 {numero}: │{barra:30s}│ {frecuencia:4d} ({porcentaje:5.1f}%)")
                
    def juego_suma_objetivo(self):
        print("\n" + "-"*40)
        print("🎮 JUEGO DE SUMA OBJETIVO")
        print("-"*40)
        
        try:
            objetivo = int(input("Ingresa la suma objetivo (2-12): "))
            if objetivo < 2 or objetivo > 12:
                print("❌ La suma debe estar entre 2 y 12")
                return
                
            max_intentos = int(input("¿Cuántos intentos máximos? (5-20): "))
            if max_intentos < 5 or max_intentos > 20:
                print("❌ Los intentos deben estar entre 5 y 20")
                return
                
        except ValueError:
            print("❌ Por favor ingresa números válidos")
            return
            
        print(f"\n🎮 ¡JUEGO INICIADO!")
        print(f"🎯 Objetivo: Sumar {objetivo}")
        print(f"⏰ Intentos máximos: {max_intentos}")
        print("-"*40)
        
        for intento in range(1, max_intentos + 1):
            print(f"\n📍 Intento {intento}/{max_intentos}")
            
            dado1 = self.lanzar_dado()
            dado2 = self.lanzar_dado()
            suma = dado1 + dado2
            
            print(f"🎲 Lanzamiento: {dado1} + {dado2} = {suma}")
            
            if suma == objetivo:
                print(f"🎉 ¡FELICIDADES! ¡Lograste el objetivo en {intento} intentos!")
                print(f"🏆 ¡Excelente desempeño!")
                return
            else:
                diferencia = abs(suma - objetivo)
                if diferencia <= 2:
                    print(f"🔥 ¡MUY CERCA! Estás a {diferencia} del objetivo")
                elif diferencia <= 4:
                    print(f"👍 Cerca, a {diferencia} del objetivo")
                else:
                    print(f"😅 Lejos, a {diferencia} del objetivo")
                    
        print(f"\n💀 ¡GAME OVER! No lograste el objetivo {objetivo}")
        print("😔 Mejor suerte la próxima vez")
        
    def reiniciar_estadisticas(self):
        print("\n⚠️ ¿Estás seguro de que quieres reiniciar todas las estadísticas?")
        confirmacion = input("Escribe 'SÍ' para confirmar: ").strip()
        
        if confirmacion.upper() == 'SÍ':
            self.historial_lanzamientos.clear()
            self.estadisticas = {
                'total_lanzamientos': 0,
                'suma_total': 0,
                'frecuencia_numeros': Counter(),
                'rachas_seis': 0,
                'racha_actual_seis': 0
            }
            print("✅ Estadísticas reiniciadas. ¡Empieza de nuevo!")
        else:
            print("❌ Operación cancelada")
            
        input("Presiona Enter para continuar...")
        
    def ejecutar(self):
        print("🎲 ¡Bienvenido al Simulador de Lanzamiento de Dados!")
        print("🎯 Experimenta con la probabilidad y las estadísticas")
        print("📊 Todos tus lanzamientos se registran para análisis")
        time.sleep(2)
        
        while True:
            self.mostrar_menu()
            
            try:
                opcion = input("Selecciona una opción (1-9): ").strip()
                
                if opcion == "1":
                    self.lanzar_un_dado()
                elif opcion == "2":
                    self.lanzar_dos_dados()
                elif opcion == "3":
                    self.lanzar_multiples_dados()
                elif opcion == "4":
                    self.simular_multiples_lanzamientos()
                elif opcion == "5":
                    self.ver_estadisticas_detalles()
                elif opcion == "6":
                    self.ver_frecuencia_visual()
                elif opcion == "7":
                    self.juego_suma_objetivo()
                elif opcion == "8":
                    self.reiniciar_estadisticas()
                elif opcion == "9":
                    print("\n👋 ¡Gracias por usar el simulador de dados!")
                    print(f"📊 Total de lanzamientos realizados: {self.estadisticas['total_lanzamientos']}")
                    print(f"🎯 Promedio final: {self.calcular_promedio():.2f}")
                    print("¡Vuelve pronto para más experimentos!")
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
    simulador = SimuladorDados()
    simulador.ejecutar()
