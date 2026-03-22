import random
import time

class PiedraPapelTijera:
    def __init__(self):
        self.opciones = ["piedra", "papel", "tijera"]
        self.puntos_jugador = 0
        self.puntos_computadora = 0
        self.empates = 0
        self.rondas_jugadas = 0
        
    def mostrar_menu(self):
        print("\n" + "="*50)
        print("     PIEDRA, PAPEL O TIJERA")
        print("="*50)
        print(f"🏆 Puntos - Tú: {self.puntos_jugador} | CPU: {self.puntos_computadora} | Empates: {self.empates}")
        print("-"*50)
        print("Elige tu opción:")
        print("1. 🪨 Piedra")
        print("2. 📄 Papel") 
        print("3. ✂️ Tijera")
        print("4. 📊 Ver estadísticas")
        print("5. 🔄 Reiniciar juego")
        print("6. 🚪 Salir")
        print("-"*50)
        
    def obtener_eleccion_jugador(self):
        while True:
            try:
                eleccion = input("Selecciona una opción (1-6): ").strip()
                
                if eleccion == "1":
                    return "piedra"
                elif eleccion == "2":
                    return "papel"
                elif eleccion == "3":
                    return "tijera"
                elif eleccion == "4":
                    self.mostrar_estadisticas()
                    return None
                elif eleccion == "5":
                    self.reiniciar_juego()
                    return None
                elif eleccion == "6":
                    return "salir"
                else:
                    print("❌ Opción no válida. Intenta de nuevo.")
                    
            except KeyboardInterrupt:
                print("\n\n¡Hasta luego!")
                return "salir"
            except Exception:
                print("❌ Error. Intenta de nuevo.")
                
    def obtener_eleccion_computadora(self):
        return random.choice(self.opciones)
        
    def mostrar_eleccion(self, jugador, cpu):
        emojis = {
            "piedra": "🪨",
            "papel": "📄", 
            "tijera": "✂️"
        }
        
        print(f"\nTú elegiste: {emojis[jugador]} {jugador.capitalize()}")
        print("La computadora está pensando...")
        time.sleep(1)
        print(f"CPU eligió: {emojis[cpu]} {cpu.capitalize()}")
        
    def determinar_ganador(self, jugador, cpu):
        if jugador == cpu:
            return "empate"
        elif (jugador == "piedra" and cpu == "tijera") or \
             (jugador == "papel" and cpu == "piedra") or \
             (jugador == "tijera" and cpu == "papel"):
            return "jugador"
        else:
            return "computadora"
            
    def mostrar_resultado(self, resultado):
        if resultado == "empate":
            print("\n🤝 ¡EMPATE! Nadie gana esta ronda.")
            self.empates += 1
        elif resultado == "jugador":
            print("\n🎉 ¡GANASTE! ¡Bien hecho!")
            self.puntos_jugador += 1
        else:
            print("\n💀 ¡PERDISTE! La computadora te ganó.")
            self.puntos_computadora += 1
            
        self.rondas_jugadas += 1
        
    def mostrar_estadisticas(self):
        print("\n" + "="*50)
        print("        📊 ESTADÍSTICAS DEL JUEGO")
        print("="*50)
        print(f"Rondas jugadas: {self.rondas_jugadas}")
        print(f"🏆 Victorias tuyas: {self.puntos_jugador}")
        print(f"💀 Victorias CPU: {self.puntos_computadora}")
        print(f"🤝 Empates: {self.empates}")
        
        if self.rondas_jugadas > 0:
            win_rate = (self.puntos_jugador / self.rondas_jugadas) * 100
            print(f"📈 Tu porcentaje de victorias: {win_rate:.1f}%")
            
            # Mostrar rendimiento
            if self.puntos_jugador > self.puntos_computadora:
                print("🔥 ¡Vas ganando!")
            elif self.puntos_computadora > self.puntos_jugador:
                print("😅 La computadora va ganando...")
            else:
                print("⚖️ Están empatados")
        else:
            print("Aún no has jugado ninguna ronda.")
            
        print("="*50)
        input("Presiona Enter para continuar...")
        
    def reiniciar_juego(self):
        print("\n🔄 Reiniciando el juego...")
        self.puntos_jugador = 0
        self.puntos_computadora = 0
        self.empates = 0
        self.rondas_jugadas = 0
        time.sleep(1)
        print("✅ Juego reiniciado. ¡Buena suerte!")
        time.sleep(1)
        
    def jugar_ronda(self):
        self.mostrar_menu()
        
        eleccion_jugador = self.obtener_eleccion_jugador()
        
        if eleccion_jugador is None or eleccion_jugador == "salir":
            return eleccion_jugador
            
        eleccion_cpu = self.obtener_eleccion_computadora()
        
        self.mostrar_eleccion(eleccion_jugador, eleccion_cpu)
        
        resultado = self.determinar_ganador(eleccion_jugador, eleccion_cpu)
        
        self.mostrar_resultado(resultado)
        
        time.sleep(2)
        
    def jugar(self):
        print("🎮 ¡Bienvenido a Piedra, Papel o Tijera!")
        print("¿Estás listo para desafiar a la computadora?")
        time.sleep(2)
        
        while True:
            resultado = self.jugar_ronda()
            
            if resultado == "salir":
                print("\n" + "="*50)
                print("        🏆 RESULTADO FINAL")
                print("="*50)
                print(f"Victorias finales - Tú: {self.puntos_jugador} | CPU: {self.puntos_computadora}")
                
                if self.puntos_jugador > self.puntos_computadora:
                    print("🎊 ¡FELICIDADES! ¡Ganaste el juego!")
                elif self.puntos_computadora > self.puntos_jugador:
                    print("😔 La computadora ganó esta vez. ¡Sigue intentando!")
                else:
                    print("🤝 El juego terminó en empate.")
                    
                print("\n¡Gracias por jugar! ¡Vuelve pronto!")
                break
                
            # Preguntar si continuar
            continuar = input("\n¿Jugar otra ronda? (s/n): ").lower()
            if continuar != 's':
                print("\n¡Gracias por jugar!")
                break

if __name__ == "__main__":
    juego = PiedraPapelTijera()
    juego.jugar()
