#Datos
float_Tiempo = 0
int_TikTok = 0
int_Instagram = 0
int_Youtube = 0
int_Netflix = 0
int_Roblox = 0
float_TiempoTotal = 0

#Inicia la conversación
print("Hola, ¿Cual es tu nombre?")
nombre=input()
print("Mucho gusto", nombre)
print("Cuanto tiempo tomas en TikTok, Instagram, Youtube, Netflix y Roblox al dia.")
int_TikTok = float(input("¿Cuantas horas en TikTok?: "))
int_Instagram = float(input("¿Cuantas horas en Instagram?: "))
int_Youtube = float(input("¿Cuantas horas en Youtube?: "))
int_Netflix = float(input("¿Cuantas horas en Netflix?: "))
int_Roblox = float(input("¿Cuantas horas en Roblox?: "))

#Tiempo total invertido
float_Tiempo = (int_TikTok+int_Instagram+int_Youtube+int_Netflix+int_Roblox)
print("El tiempo total invertido es: %0.2f"%(float_Tiempo))

#Porcentaje del dia utilizado para las actividades digitales
float_TiempoTotal = (float_Tiempo/24*100)
print("Tu porcentaje del dia usado en actividades digitales es de: %0.2f"%(float_TiempoTotal))
