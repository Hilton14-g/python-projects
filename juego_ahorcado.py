import random
import time
from collections import Counter

class JuegoAhorcado:
    def __init__(self):
        self.categorias_palabras = {
            'animales': [
                'ELEFANTE', 'GATO', 'PERRO', 'LEON', 'TIGRE', 'JIRAFA', 'CEBRA',
                'MONO', 'CABALLO', 'VACA', 'CERDO', 'OVEJA', 'CONEJO', 'RATON',
                'AGUILA', 'COLIBRI', 'PINGUINO', 'TIBURON', 'BALLENA', 'DOLFIN'
            ],
            'paises': [
                'MEXICO', 'ARGENTINA', 'BRASIL', 'CHILE', 'COLOMBIA', 'PERU',
                'ESPAÑA', 'FRANCIA', 'ITALIA', 'ALEMANIA', 'REINO UNIDO',
                'ESTADOS UNIDOS', 'CANADA', 'JAPON', 'CHINA', 'INDIA',
                'AUSTRALIA', 'EGIPTO', 'SUDAFRICA', 'RUSIA'
            ],
            'frutas': [
                'MANZANA', 'PLATANO', 'NARANJA', 'UVA', 'FRESA', 'SANDIA',
                'MELON', 'MANGO', 'PINA', 'KIWI', 'CEREZA', 'DURAZNO',
                'PERA', 'LIMON', 'MANDARINA', 'PAPAYA', 'GUAYABA', 'COCO'
            ],
            'deportes': [
                'FUTBOL', 'BASKETBALL', 'TENNIS', 'NATACION', 'ATLETISMO',
                'BEBISBOL', 'GOLF', 'HOCKEY', 'RUGBY', 'VOLEIBOL',
                'BOXEO', 'CICLISMO', 'ESQUI', 'SURF', 'BALONMANO'
            ],
            'tecnologia': [
                'COMPUTADORA', 'TELEFONO', 'INTERNET', 'SOFTWARE', 'HARDWARE',
                'PROGRAMACION', 'ALGORITMO', 'DATABASE', 'NETWORK', 'CLOUD',
                'ARTIFICIAL', 'INTELIGENCIA', 'ROBOT', 'CODIGO', 'SISTEMA'
            ]
        }
        
        self.estados_ahorcado = [
            '''
               +---+
                   |
                   |
                   |
                   |
                   |
            =========
            ''',
            '''
               +---+
               O   |
                   |
                   |
                   |
                   |
            =========
            ''',
            '''
               +---+
               O   |
               |   |
                   |
                   |
                   |
            =========
            ''',
            '''
               +---+
               O   |
              /|   |
                   |
                   |
                   |
            =========
            ''',
            '''
               +---+
               O   |
              /|\\  |
                   |
                   |
                   |
            =========
            ''',
            '''
               +---+
               O   |
              /|\\  |
              /    |
                   |
                   |
            =========
            ''',
            '''
               +---+
               O   |
              /|\\  |
              / \\  |
                   |
                   |
            =========
            '''
        ]
        
        self.puntuacion = 0
        self.partidas_jugadas = 0
        self.partidas_ganadas = 0
        self.racha_actual = 0
        self.mejor_racha = 0
        
    def mostrar_menu(self):
        print("\n" + "="*60)
        print("     🎮 JUEGO DEL AHORCADO 🎮")
        print("="*60)
        print(f"🏆 Puntuación: {self.puntuacion}")
        print(f"📊 Partidas: {self.partidas_ganadas}/{self.partidas_jugadas}")
        print(f"🔥 Racha actual: {self.racha_actual} | Mejor: {self.mejor_racha}")
        print("-"*60)
        print("Opciones:")
        print("1. 🎮 Jugar (categoría aleatoria)")
        print("2. 🎯 Elegir categoría")
        print("3. 📊 Ver estadísticas")
        print("4. 🏆 Ver tabla de líderes")
        print("5. 🔄 Reiniciar puntuación")
        print("6. 🚪 Salir")
        print("-"*60)
        
    def elegir_categoria(self):
        print("\n" + "-"*40)
        print("📂 ELIGE UNA CATEGORÍA")
        print("-"*40)
        
        categorias = list(self.categorias_palabras.keys())
        for i, categoria in enumerate(categorias, 1):
            print(f"{i}. {categoria.capitalize()}")
            
        try:
            opcion = int(input("Selecciona una categoría (1-5): "))
            if 1 <= opcion <= len(categorias):
                return categorias[opcion - 1]
            else:
                print("❌ Opción no válida")
                return None
        except ValueError:
            print("❌ Ingresa un número válido")
            return None
            
    def seleccionar_palabra(self, categoria=None):
        if categoria:
            palabras = self.categorias_palabras[categoria]
        else:
            # Elegir categoría aleatoria
            categoria = random.choice(list(self.categorias_palabras.keys()))
            palabras = self.categorias_palabras[categoria]
            
        return random.choice(palabras), categoria
        
    def mostrar_estado_juego(self, palabra, letras_adivinadas, letras_erroneas, intentos_restantes):
        print("\n" + "="*50)
        print(f"🎮 JUEGO DEL AHORCADO")
        print("="*50)
        
        # Mostrar ahorcado
        print(self.estados_ahorcado[6 - intentos_restantes])
        
        # Mostrar palabra con guiones
        palabra_mostrada = ""
        for letra in palabra:
            if letra in letras_adivinadas:
                palabra_mostrada += letra + " "
            else:
                palabra_mostrada += "_ "
                
        print(f"\n🔤 Palabra: {palabra_mostrada}")
        print(f"❌ Letras erróneas: {' '.join(letras_erroneas) if letras_erroneas else 'Ninguna'}")
        print(f"💪 Intentos restantes: {intentos_restantes}")
        
    def obtener_letra_jugador(self, letras_adivinadas, letras_erroneas):
        while True:
            try:
                letra = input("\nIngresa una letra: ").upper().strip()
                
                if len(letra) != 1:
                    print("❌ Ingresa solo una letra")
                    continue
                    
                if not letra.isalpha():
                    print("❌ Ingresa solo letras del alfabeto")
                    continue
                    
                if letra in letras_adivinadas:
                    print("⚠️  Ya has intentado esa letra")
                    continue
                    
                if letra in letras_erroneas:
                    print("⚠️  Ya intentaste esa letra y fue incorrecta")
                    continue
                    
                return letra
                
            except KeyboardInterrupt:
                print("\n\n👋 ¡Hasta luego!")
                return None
            except Exception:
                print("❌ Error al leer la letra")
                continue
                
    def jugar_partida(self, categoria=None):
        palabra, categoria_usada = self.seleccionar_palabra(categoria)
        letras_adivinadas = set()
        letras_erroneas = set()
        intentos_restantes = 6
        puntos_partida = 0
        
        print(f"\n🎮 ¡NUEVA PARTIDA!")
        print(f"📂 Categoría: {categoria_usada.upper()}")
        print(f"🔤 La palabra tiene {len(palabra)} letras")
        print(f"💡 Pista: Empieza con '{palabra[0]}'")
        
        # Dar la primera letra automáticamente
        letras_adivinadas.add(palabra[0])
        
        while intentos_restantes > 0:
            self.mostrar_estado_juego(palabra, letras_adivinadas, letras_erroneas, intentos_restantes)
            
            # Verificar si se ha ganado
            palabra_completa = True
            for letra in palabra:
                if letra not in letras_adivinadas:
                    palabra_completa = False
                    break
                    
            if palabra_completa:
                puntos_partida = intentos_restantes * 10
                self.puntuacion += puntos_partida
                self.partidas_ganadas += 1
                self.racha_actual += 1
                if self.racha_actual > self.mejor_racha:
                    self.mejor_racha = self.racha_actual
                    
                print(f"\n🎉 ¡FELICIDADES! ¡GANASTE!")
                print(f"🔤 Palabra: {palabra}")
                print(f"🏆 Puntos ganados: {puntos_partida}")
                print(f"🔥 Racha actual: {self.racha_actual}")
                return True
                
            letra = self.obtener_letra_jugador(letras_adivinadas, letras_erroneas)
            if letra is None:
                return False
                
            if letra in palabra:
                letras_adivinadas.add(letra)
                print(f"✅ ¡Correcto! La letra '{letra}' está en la palabra")
            else:
                letras_erroneas.add(letra)
                intentos_restantes -= 1
                print(f"❌ ¡Incorrecto! La letra '{letra}' no está en la palabra")
                
        # Se acabaron los intentos
        self.racha_actual = 0
        print(f"\n💀 ¡GAME OVER! ¡PERDISTE!")
        print(f"🔤 La palabra era: {palabra}")
        print(f"💪 Racha actual: {self.racha_actual}")
        return False
        
    def ver_estadisticas(self):
        print("\n" + "="*50)
        print("        📊 ESTADÍSTICAS DEL JUEGO")
        print("="*50)
        
        if self.partidas_jugadas == 0:
            print("Aún no has jugado ninguna partida")
            return
            
        win_rate = (self.partidas_ganadas / self.partidas_jugadas) * 100
        
        print(f"🎮 Partidas totales: {self.partidas_jugadas}")
        print(f"🏆 Partidas ganadas: {self.partidas_ganadas}")
        print(f"💀 Partidas perdidas: {self.partidas_jugadas - self.partidas_ganadas}")
        print(f"📈 Tasa de victorias: {win_rate:.1f}%")
        print(f"🏆 Puntuación total: {self.puntuacion}")
        print(f"🔥 Racha actual: {self.racha_actual}")
        print(f"🏅 Mejor racha: {self.mejor_racha}")
        
        if self.partidas_jugadas > 0:
            promedio_puntos = self.puntuacion / self.partidas_jugadas
            print(f"📊 Promedio de puntos por partida: {promedio_puntos:.1f}")
            
        # Mensaje de rendimiento
        if win_rate >= 70:
            print("🔥 ¡Eres un maestro del ahorcado!")
        elif win_rate >= 50:
            print("⭐ ¡Muy buen desempeño!")
        elif win_rate >= 30:
            print("👍 Estás mejorando!")
        else:
            print("😅 Sigue practicando, mejorarás!")
            
    def ver_tabla_lideres(self):
        print("\n" + "="*50)
        print("        🏆 TABLA DE LÍDERES")
        print("="*50)
        
        # Simular tabla de líderes (en una versión real se guardaría en archivo)
        lideres = [
            {"nombre": "CAMPEÓN", "puntuacion": 5000, "partidas": 50},
            {"nombre": "MAESTRO", "puntuacion": 3500, "partidas": 40},
            {"nombre": "EXPERTO", "puntuacion": 2500, "partidas": 30},
            {"nombre": "HÁBIL", "puntuacion": 1500, "partidas": 20},
            {"nombre": "TÚ", "puntuacion": self.puntuacion, "partidas": self.partidas_jugadas}
        ]
        
        # Ordenar por puntuación
        lideres.sort(key=lambda x: x['puntuacion'], reverse=True)
        
        print(f"{'RANK':<6} {'JUGADOR':<12} {'PUNTOS':<10} {'PARTIDAS':<10} {'WIN%':<8}")
        print("-" * 50)
        
        for i, lider in enumerate(lideres, 1):
            if lider['partidas'] > 0:
                win_rate = (lider['puntuacion'] // (lider['partidas'] * 10)) * 100  # Aproximado
                if win_rate > 100:
                    win_rate = 100
            else:
                win_rate = 0
                
            medalla = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else "  "
            
            print(f"{i:<6} {medalla} {lider['nombre']:<10} {lider['puntuacion']:<10} "
                  f"{lider['partidas']:<10} {win_rate:<8}")
                  
        # Posición del jugador
        posicion = next((i for i, l in enumerate(lideres, 1) 
                        if l['nombre'] == 'TÚ'), 0)
        
        if posicion <= 3:
            print(f"\n🎊 ¡Estás en el TOP 3! Posición #{posicion}")
        elif posicion <= 5:
            print(f"\n👍 ¡Buen trabajo! Posición #{posicion}")
        else:
            print(f"\n💪 Sigue esforzándote para mejorar tu posición!")
            
    def reiniciar_puntuacion(self):
        print("\n⚠️ ¿Estás seguro de que quieres reiniciar toda tu puntuación?")
        confirmacion = input("Escribe 'SÍ' para confirmar: ").strip()
        
        if confirmacion.upper() == 'SÍ':
            self.puntuacion = 0
            self.partidas_jugadas = 0
            self.partidas_ganadas = 0
            self.racha_actual = 0
            self.mejor_racha = 0
            print("✅ Puntuación reiniciada. ¡Empieza de nuevo!")
        else:
            print("❌ Operación cancelada")
            
        input("Presiona Enter para continuar...")
        
    def ejecutar(self):
        print("🎮 ¡Bienvenido al Juego del Ahorcado!")
        print("🔤 Adivina la palabra antes de que se complete el ahorcado")
        print("🏆 Acumula puntos y mantén tu racha de victorias")
        time.sleep(2)
        
        while True:
            self.mostrar_menu()
            
            try:
                opcion = input("Selecciona una opción (1-6): ").strip()
                
                if opcion == "1":
                    self.partidas_jugadas += 1
                    self.jugar_partida()
                    
                elif opcion == "2":
                    categoria = self.elegir_categoria()
                    if categoria:
                        self.partidas_jugadas += 1
                        self.jugar_partida(categoria)
                        
                elif opcion == "3":
                    self.ver_estadisticas()
                    
                elif opcion == "4":
                    self.ver_tabla_lideres()
                    
                elif opcion == "5":
                    self.reiniciar_puntuacion()
                    
                elif opcion == "6":
                    print("\n👋 ¡Gracias por jugar al Ahorcado!")
                    print(f"🏆 Puntuación final: {self.puntuacion}")
                    print(f"📊 Récord final: {self.partidas_ganadas}/{self.partidas_jugadas} partidas ganadas")
                    print(f"🔅 Mejor racha: {self.mejor_racha}")
                    print("¡Vuelve pronto para seguir jugando!")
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
    juego = JuegoAhorcado()
    juego.ejecutar()
