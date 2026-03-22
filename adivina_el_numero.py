import random
import time

class AdivinaElNumero:
    def __init__(self):
        self.numero_secreto = 0
        self.intentos = 0
        self.max_intentos = 0
        self.rango_min = 1
        self.rango_max = 100
        self.jugadas_ganadas = 0
        self.jugadas_perdidas = 0
        self.total_intentos_historicos = 0
        
    def mostrar_menu(self):
        print("\n" + "="*50)
        print("     🎯 ADIVINA EL NÚMERO SECRETO 🎯")
        print("="*50)
        print(f"📊 Estadísticas: Ganadas: {self.jugadas_ganadas} | Perdidas: {self.jugadas_perdidas}")
        print(f"🎯 Promedio de intentos: {self.calcular_promedio_intentos():.1f}")
        print("-"*50)
        print("Opciones:")
        print("1. 🎮 Jugar (Nivel 1-100)")
        print("2. 🔥 Jugar (Nivel 1-500)")
        print("3. 💀 Jugar (Nivel 1-1000)")
        print("4. 🎯 Jugar (Rango personalizado)")
        print("5. 📊 Ver estadísticas detalladas")
        print("6. 🔄 Reiniciar estadísticas")
        print("7. 🚪 Salir")
        print("-"*50)
        
    def calcular_promedio_intentos(self):
        if self.jugadas_ganadas == 0:
            return 0
        return self.total_intentos_historicos / self.jugadas_ganadas
        
    def configurar_dificultad(self, min_val, max_val):
        self.rango_min = min_val
        self.rango_max = max_val
        
        # Configurar límite de intentos según el rango
        if max_val <= 100:
            self.max_intentos = 10
        elif max_val <= 500:
            self.max_intentos = 15
        else:
            self.max_intentos = 20
            
    def generar_numero_secreto(self):
        self.numero_secreto = random.randint(self.rango_min, self.rango_max)
        self.intentos = 0
        
    def obtener_adivinanza(self):
        while True:
            try:
                adivinanza = input(f"\nIngresa tu número ({self.rango_min}-{self.rango_max}): ").strip()
                numero = int(adivinanza)
                
                if numero < self.rango_min or numero > self.rango_max:
                    print(f"❌ El número debe estar entre {self.rango_min} y {self.rango_max}")
                    continue
                    
                return numero
                
            except ValueError:
                print("❌ Por favor ingresa un número válido")
            except KeyboardInterrupt:
                print("\n\n👋 ¡Hasta luego!")
                return None
                
    def dar_pista(self, adivinanza):
        self.intentos += 1
        
        if adivinanza == self.numero_secreto:
            return "correcto"
        elif adivinanza < self.numero_secreto:
            return "muy_bajo"
        else:
            return "muy_alto"
            
    def mostrar_pista(self, resultado, adivinanza):
        if resultado == "correcto":
            print(f"\n🎉 ¡FELICIDADES! ¡ADIVINASTE EL NÚMERO!")
            print(f"✅ El número secreto era: {self.numero_secreto}")
            print(f"🎯 Lo lograste en {self.intentos} intentos")
            
            # Mensaje según rendimiento
            if self.intentos <= 3:
                print("🔥 ¡Increíble! Eres un genio adivinando!")
            elif self.intentos <= 5:
                print("⭐ ¡Excelente! Muy buen desempeño!")
            elif self.intentos <= 8:
                print("👍 ¡Bien hecho! Buen trabajo!")
            else:
                print("😅 Lo lograste, pero puedes mejorar!")
                
        elif resultado == "muy_bajo":
            diferencia = self.numero_secreto - adivinanza
            if diferencia <= 5:
                print(f"❌ {adivinanza} está MUY CERCA pero por debajo 🔽")
            elif diferencia <= 15:
                print(f"❌ {adivinanza} está bajo, pero cerca 🔽")
            else:
                print(f"❌ {adivinanza} está MUY BAJO 🔽🔽")
                
        elif resultado == "muy_alto":
            diferencia = adivinanza - self.numero_secreto
            if diferencia <= 5:
                print(f"❌ {adivinanza} está MUY CERCA pero por encima 🔼")
            elif diferencia <= 15:
                print(f"❌ {adivinanza} está alto, pero cerca 🔼")
            else:
                print(f"❌ {adivinanza} está MUY ALTO 🔼🔼")
                
        # Mostrar intentos restantes
        restantes = self.max_intentos - self.intentos
        if restantes > 0:
            print(f"⏰ Te quedan {restantes} intentos")
        else:
            print("⚠️ ¡Último intento!")
            
    def jugar_ronda(self):
        print(f"\n🎮 ¡NUEVO JUEGO!")
        print(f"🎯 He pensado en un número entre {self.rango_min} y {self.rango_max}")
        print(f"⏰ Tienes {self.max_intentos} intentos para adivinarlo")
        print(f"💡 Pista: El número es {'PAR' if self.numero_secreto % 2 == 0 else 'IMPAR'}")
        
        while self.intentos < self.max_intentos:
            adivinanza = self.obtener_adivinanza()
            if adivinanza is None:
                return False
                
            resultado = self.dar_pista(adivinanza)
            self.mostrar_pista(resultado, adivinanza)
            
            if resultado == "correcto":
                self.jugadas_ganadas += 1
                self.total_intentos_historicos += self.intentos
                return True
                
        # Se acabaron los intentos
        print(f"\n💀 ¡GAME OVER! Se acabaron tus intentos")
        print(f"❌ El número secreto era: {self.numero_secreto}")
        self.jugadas_perdidas += 1
        return False
        
    def configurar_rango_personalizado(self):
        print("\n" + "-"*40)
        print("🎯 CONFIGURACIÓN DE RANGO PERSONALIZADO")
        print("-"*40)
        
        try:
            min_val = int(input("Número mínimo: "))
            max_val = int(input("Número máximo: "))
            
            if min_val >= max_val:
                print("❌ El mínimo debe ser menor que el máximo")
                return False
                
            if max_val - min_val < 10:
                print("❌ El rango debe tener al menos 10 números")
                return False
                
            self.configurar_dificultad(min_val, max_val)
            return True
            
        except ValueError:
            print("❌ Por favor ingresa números válidos")
            return False
            
    def mostrar_estadisticas_detalles(self):
        print("\n" + "="*60)
        print("           📊 ESTADÍSTICAS DETALLADAS")
        print("="*60)
        
        total_jugadas = self.jugadas_ganadas + self.jugadas_perdidas
        
        if total_jugadas == 0:
            print("Aún no has jugado ninguna partida.")
            print("="*60)
            input("Presiona Enter para continuar...")
            return
            
        win_rate = (self.jugadas_ganadas / total_jugadas) * 100
        promedio_intentos = self.calcular_promedio_intentos()
        
        print(f"🎮 Partidas totales: {total_jugadas}")
        print(f"🏆 Partidas ganadas: {self.jugadas_ganadas}")
        print(f"💀 Partidas perdidas: {self.jugadas_perdidas}")
        print(f"📈 Tasa de victorias: {win_rate:.1f}%")
        print(f"🎯 Promedio de intentos (victorias): {promedio_intentos:.1f}")
        
        # Rendimiento
        if win_rate >= 80:
            print("🔥 ¡Eres un maestro adivinando!")
        elif win_rate >= 60:
            print("⭐ ¡Muy buen desempeño!")
        elif win_rate >= 40:
            print("👍 Estás mejorando!")
        else:
            print("😅 Sigue practicando, mejorarás!")
            
        # Mejor racha
        if self.jugadas_ganadas >= 5:
            print("🎊 ¡Tienes una excelente racha de victorias!")
            
        print("="*60)
        input("Presiona Enter para continuar...")
        
    def reiniciar_estadisticas(self):
        print("\n⚠️ ¿Estás seguro de que quieres reiniciar todas las estadísticas?")
        confirmacion = input("Escribe 'SÍ' para confirmar: ").strip()
        
        if confirmacion.upper() == 'SÍ':
            self.jugadas_ganadas = 0
            self.jugadas_perdidas = 0
            self.total_intentos_historicos = 0
            print("✅ Estadísticas reiniciadas. ¡Nueva oportunidad!")
        else:
            print("❌ Operación cancelada")
            
        input("Presiona Enter para continuar...")
        
    def ejecutar(self):
        print("🎯 ¡Bienvenido a 'Adivina el Número'!")
        print("🤖 La computadora pensará un número y tú debes adivinarlo")
        print("🎮 ¡Demuestra tu habilidad de adivinación!")
        time.sleep(2)
        
        while True:
            self.mostrar_menu()
            
            try:
                opcion = input("Selecciona una opción (1-7): ").strip()
                
                if opcion == "1":
                    # Nivel fácil
                    self.configurar_dificultad(1, 100)
                    self.generar_numero_secreto()
                    self.jugar_ronda()
                    
                elif opcion == "2":
                    # Nivel medio
                    self.configurar_dificultad(1, 500)
                    self.generar_numero_secreto()
                    self.jugar_ronda()
                    
                elif opcion == "3":
                    # Nivel difícil
                    self.configurar_dificultad(1, 1000)
                    self.generar_numero_secreto()
                    self.jugar_ronda()
                    
                elif opcion == "4":
                    # Rango personalizado
                    if self.configurar_rango_personalizado():
                        self.generar_numero_secreto()
                        self.jugar_ronda()
                        
                elif opcion == "5":
                    # Estadísticas
                    self.mostrar_estadisticas_detalles()
                    
                elif opcion == "6":
                    # Reiniciar estadísticas
                    self.reiniciar_estadisticas()
                    
                elif opcion == "7":
                    # Salir
                    print("\n👋 ¡Gracias por jugar!")
                    if self.jugadas_ganadas > 0:
                        print(f"🏆 Tu rendimiento final: {self.jugadas_ganadas} victorias")
                        print(f"🎯 Promedio de intentos: {self.calcular_promedio_intentos():.1f}")
                    print("¡Vuelve pronto para seguir desafiando a la computadora!")
                    break
                    
                else:
                    print("❌ Opción no válida. Intenta de nuevo.")
                    
            except KeyboardInterrupt:
                print("\n\n👋 ¡Hasta luego!")
                break
            except Exception as e:
                print(f"❌ Error: {e}")
                
            # Preguntar si continuar
            if opcion != "7":
                continuar = input("\n¿Jugar otra partida? (s/n): ").lower()
                if continuar != 's':
                    print("\n¡Gracias por jugar!")
                    break

if __name__ == "__main__":
    juego = AdivinaElNumero()
    juego.ejecutar()
