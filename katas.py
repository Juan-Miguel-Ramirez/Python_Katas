'''1. Escribe una función que reciba una cadena de texto como parámetro y devuelva un diccionario con las frecuencias
de cada letra en la cadena. Los espacios no deben ser considerados.'''
def letter_count(text):
    text_as_list = list(text.lower()) #convierte la cadena de tetxo en una lista, además convierte todas la letras en minúscula.
    frecuency = {} #diccionario vacío donde se almacenará el conteo de letras.

    for i in text_as_list: #i = letra del tetxo
        if i != " ": #ignora los espacios
            if i in frecuency:
                frecuency[i] += 1
            else:
                frecuency[i] = 1
    return frecuency    
text = "Texto de prueba para contar prefuencia de repeticion de cada letra"
print(letter_count(text))

'''2. Dada una lista de números, obtén una nueva lista con el doble de cada valor. Usa la función map()'''
num_list = [1,2,3,4,5]
new_num_list = list(map(lambda x: x*2,num_list)) #crea una lista ejecutando la funcion lambda con cada elemento de la lista original
print(new_num_list)

'''3. Escribe una función que tome una lista de palabras y una palabra objetivo como parámetros. La función debe
devolver una lista con todas las palabras de la lista original que contengan la palabra objetivo.'''
word_list = "paloma ha comprado palomitas para derle de comer a las palomas".split()
target = "palom"
def find_word(word_list, target):
    result = []
    for i in word_list:
        if target in i:
            result.append(i)
    return result

print(find_word(word_list,target))

'''4. Genera una función que calcule la diferencia entre los valores de dos listas. Usa la función map()'''
def find_differences(list1, list2):
    # convertir listas en sets para poder usar symmetric_difference
    set1 = set(list1)
    set2 = set(list2)
    
    result = map(lambda x: x, set1.symmetric_difference(set2))
    
    return list(result)

list1 = ["a","b","c","d","e"]
list2 = ["c","d","e","f","g"]

print(find_differences(list1,list2))

'''5. Ecribe una función que tome una lista de números como parámetro y un valor opcional nota_aprobado, que por
defecto es 5. La función debe calcular la media de los números en la lista y determinar si la media es mayor o igual
que nota aprobado. Si es así, el estado será "aprobado", de lo contrario, será "suspenso". La función debe devolver
una tupla que contenga la media y el estado.'''

def pass_calculator(values,cut = 5):
    sum = 0
    for i in values:
        sum += i
    
    average = sum / 2

    if average >= cut:
        print(f"Estas aprobado con un {average}")
    else:
        print("Bienvenido a las recuperaciones")
        
values = [2,5]

pass_calculator(values)

'''6. Escribe una función que calcule el factorial de un número de manera recursiva.'''
def factorial(n):
    if n == 0 or n == 1:  # detiene la recursión
        return 1
    else:
        return n * factorial(n-1)  # recursión


print(factorial(5))

'''7. Genera una función que convierta una lista de tuplas a una lista de strings. Usa la función map()'''
def tuple_to_string(tuple_list):
    
    return list(map(lambda x: ",".join(map(str, x)), tuple_list))


tuples = [(1, 2), (3, 4), (5, 6)]
print(tuple_to_string(tuples))

'''8. Escribe un programa que pida al usuario dos números e intente dividirlos. Si el usuario ingresa un valor no numérico
o intenta dividir por cero, maneja esas excepciones de manera adecuada. Asegúrate de mostrar un mensaje
indicando si la división fue exitosa o no.'''

try:
    print("Introduzca un dividendo: ")
    dividen = int(input())
    print("Introduzca un divisor: ")
    divisor = int(input())
    result = dividen / divisor

    print(f"{dividen} entre {divisor} es {result}")

except ValueError:
    print("Introduzca un número")
    
except ZeroDivisionError:
    print("No se puede dividir entre 0")

'''9. Escribe una función que tome una lista de nombres de mascotas como parámetro y devuelva una nueva lista
excluyendo ciertas mascotas prohibidas en España. La lista de mascotas a excluir es ["Mapache", "Tigre",
"Serpiente Pitón", "Cocodrilo", "Oso"].Usa la función filter()'''

pets_prohibited = ["Mapache", "Tigre","Serpiente Pitón", "Cocodrilo", "Oso"]
pets = ["Mapache","Perro","Gato","Uron","Tigre","Serpiente Pitón","Canario","Cocodrilo","Loro","Oso","Pez"]


allowed_pets = list(filter(lambda pet: pet not in pets_prohibited, pets)) #usa la funcion lambda para comprobar que los animales de la lista pets_prohibited no estan en la lista pets (filter solo añadirá a la lista allowes_pets los que la funcion devuleva como True)

print(allowed_pets)


'''10. Escribe una función que reciba una lista de números y calcule su promedio. Si la lista está vacía, lanza una
excepción personalizada y maneja el error adecuadamente.'''
def average_calculator(num_list):
    try:
        if not num_list:  # comprueba si la lista esta vacia antes de intentar la operación
            raise ValueError("No hay números en la lista") # si está vacía "fuerza" a devolver un ValueError
        
        suma = 0
        count = 0
        for i in num_list:
            suma += i
            count += 1
        average = suma / count
        return print(f"La media es {average}")
        

    except TypeError:  # si la lista contiene algo que no sea número
        print("Introduzca una lista de números válida")
    except ValueError:  # lista vacía
        print("No hay números en la lista")

    
num_list = [2,4]  
average_calculator(num_list)

'''11. Escribe un programa que pida al usuario que introduzca su edad. Si el usuario ingresa un valor no numérico o un
valor fuera del rango esperado (por ejemplo, menor que 0 o mayor que 120), maneja las excepciones
adecuadamente.'''

print("introduce tu edad")

try:
    user_age = int(input())
    if user_age < 0:
        print(f"{user_age} no es una edad válida")
    elif user_age > 120:
        print(f"{user_age} no es una edad válida")
    else:
        print(f"Tu edad es {user_age}")
except ValueError:
    print("Introduce un valor válido")

'''12. Genera una función que al recibir una frase devuelva una lista con la longitud de cada palabra. Usa la función map()'''
def word_counter(phrase):
    phrase_as_list = phrase.split() #convierte la frase en una lista
    letter_counter= list(map(len,phrase_as_list)) #usa len para contar cuantas letras tiene cada palabra de la lista, con map añaden a la lista final
    return print(letter_counter)
   
phrase = "Hola que tal"
word_counter(phrase)

'''13. Genera una función la cual, para un conjunto de caracteres, devuelva una lista de tuplas con cada letra en
mayúsculas y minúsculas. Las letras no pueden estar repetidas .Usa la función map()'''
def up_low_lister(characters):
    
    lower_chars = list(''.join(characters).lower())#primero normaliza todos los caracteres convirtiendolos a minusculas, asi set() podra detectar los repetidos (no interpreta como repetida un aletra mayuscula y minuscula)
    

    unique_chars = set(lower_chars) #usando set() eliminamos los caracteres duplicados
    
    result = list(map(lambda character: (character.upper(), character.lower()), unique_chars))
    
    return print(result)


characters = ["a","A","b","B","c","C","D"]
up_low_lister(characters)

'''14. Crea una función que retorne las palabras de una lista de palabras que comience con una letra en especifico. Usa la
función filter()'''
def word_filter(letter,word_list):
    words_filtered_list = list(filter(lambda word: word.startswith(letter),word_list))#usa .startswith() para filtrar las palabras de la lista que empiezan por la letra que le pasamos como argumento
    return print(words_filtered_list)
letter = "h"
word_list = ["hola","que","tal","hablas","hebreo","por","lo","que","veo"]
word_filter(letter,word_list)

'''15. Crea una función lambda que sume 3 a cada número de una lista dada.'''
number_list = [1,2,3]
result = list(map(lambda x: x+3,number_list))
print(result)

'''16. Escribe una función que tome una cadena de texto y un número entero n como parámetros y devuelva una lista de
todas las palabras que sean más largas que n. Usa la función filter()'''
def longer_words(text, n):
    words_as_list = text.split()
    
    def longer_than(word):
        return len(word) > n #esta función es para usarla como condición en el filter, "word" es cada elemento de la lista

    result = list(filter(longer_than, words_as_list))
    return result

text = "Esta es una frase de prueba"
n = 3
print(longer_words(text, n))

'''17. Crea una función que tome una lista de dígitos y devuelva el número correspondiente. Por ejemplo, [5,7,2]
corresponde al número quinientos setenta y dos (572). Usa la función reduce()'''
from functools import reduce

def list_to_number(digits):
    
    return reduce(lambda x, y: x*10 + y, digits) #reduce() multiplica por 10 cada digito y le suma el siguiente sucesivamente, por ejemplo 5*10=50, 50+7=57, 57*10=570, 570+2=572


digits = [5,7,2]
print(list_to_number(digits))

'''18. Escribe un programa en Python que cree una lista de diccionarios que contenga información de estudiantes
(nombre, edad, calificación) y use la función filter para extraer a los estudiantes con una calificación mayor o igual a
90. Usa la función filter()'''
jackson_school_stundets = [
    {"nombre":"Joel", "edad":56, "calificacion":100},
    {"nombre":"Ellie", "edad":19, "calificacion":70},
    {"nombre":"Abby", "edad":20, "calificacion":20},
    {"nombre":"Dina", "edad":20, "calificacion":80}
]

better_scores = list(filter(lambda x: x["calificacion"] >= 90, jackson_school_stundets))

print(better_scores)

'''19. Crea una función lambda que filtre los números impares de una lista dada.'''
number_list = [1,2,3,4,5]
odd_numbers = list(filter(lambda x: x % 2 !=0,number_list))
print(odd_numbers)

'''20. Para una lista con elementos tipo integer y string obtén una nueva lista sólo con los valores int. Usa la función
filter()'''
elements_list = [1,2,"perro",3,"gato",4,"Manuel"]
int_list = list(filter(lambda x: type(x) == int,elements_list)) #filra el contenido de la lista usando type()
print(int_list)

'''21. Crea una función que calcule el cubo de un número dado mediante una función lambda'''
n = 5
result = lambda n: n**3
print(result(n))

'''22. Dada una lista numérica, obtén el producto total de los valores de dicha lista.Usa la función reduce() .'''
from functools import reduce
num_list = [1,2,3,4,5]
result = reduce(lambda x, y: x * y, num_list)
print(result)

'''23. Concatena una lista de palabras.Usa la función reduce() .'''
from functools import reduce
words_list = ["ayer","comi","croquetas","de","jamon"]
result = reduce(lambda x,y: x + " " + y,words_list)
print(result)

'''24. Calcula la diferencia total en los valores de una lista. Usa la función reduce() .'''
from functools import reduce
num_list = [100,20,40,39]
result = reduce(lambda x,y: x - y,num_list)
print(result)

'''25. Crea una función que cuente el número de caracteres en una cadena de texto dada.'''
def counter(text):
    text_list = text.split()
    count = 0
    for i in text:
        count += 1
    return count
text = "El sueño va sobre el tiempo flotando como un velero"
print(counter(text))

'''26. Crea una función lambda que calcule el resto de la división entre dos números dados.'''
result = lambda x,y: x%y
print(result(12,5))

'''27. Crea una función que calcule el promedio de una lista de números.'''
def average(n_list):
    sum = 0
    count = 0
    for i in n_list:
        sum += i
        count += 1
    return sum / count

num_list = [2,4,5,7]
print(average(num_list))

'''28. Crea una función que busque y devuelva el primer elemento duplicado en una lista dada.'''
def duplicate_finder(e_list):
    docker = None
    for i in e_list:
        if i == docker:
            return docker
        else:
            docker = i
    print(docker)

elements_list = [2,"tarta",65,"secreto",9,"tarta"]
duplicate_finder(elements_list)

'''29. Crea una función que convierta una variable en una cadena de texto y enmascare todos los caracteres con el
carácter '#', excepto los últimos cuatro'''
def masker(text):
    text = str(text) #convierte en string la variable
    masked = '#' * (len(text)-4) + text[-4:]
    return masked

text = "contraseña"
print(masker(text))

'''30. Crea una función que determine si dos palabras son anagramas, es decir, si están formadas por las mismas letras
pero en diferente orden.'''
def anagram_analyzer(word1, word2):
    return sorted(word1) == sorted(word2)#con sorted() se ordenan las letras de las palabras, si ambas palabras coinciden sera un anamagra (true), si no, devolverá false

print(f"Ejemplo 1: {anagram_analyzer("amor","roma")}")
print(f"Ejemplo 2: {anagram_analyzer("amor","aroma")}")

'''31. Crea una función que solicite al usuario ingresar una lista de nombres y luego solicite un nombre para buscar en
esa lista. Si el nombre está en la lista, se imprime un mensaje indicando que fue encontrado, de lo contrario, se
lanza una excepción.'''
print("Introduza una lista de nombres, separados por una ,")
names_list = input().split(",")
print("Introduzca un nombre para buscar en la lista")
name = input()

print(f"Lista de nombres: {names_list} y nombre: {name} registrados correctamente")

def name_finder(names_list,name):
    if name in names_list:
        print(f"El nombre {name} se ha encontrado en la lista")
    else:
        raise Exception("Nombre no encontrado")
    
name_finder(names_list,name)

'''32. Crea una función que tome un nombre completo y una lista de empleados, busque el nombre completo en la lista y
devuelve el puesto del empleado si está en la lista, de lo contrario, devuelve un mensaje indicando que la persona
no trabaja aquí.'''
def worker_finder(name,workers_list):
    for worker in workers_list:
        if name == worker.get("name"):
            return print(f"El trabajador {name} tiene un puesto de {worker.get("job")} en esta empresa")
        
    return print(f"El empleado {name} no trabaja aquí")

workers_list = [
    {"name":"Juan","job":"Electricista"},
    {"name":"Ana","job":"Contable"},
    {"name":"Julian","job":"Mecánico"},
    {"name":"Paula","job":"Director"},
    {"name":"Jose","job":"CEO"}
]

worker_finder("Jose",workers_list)
worker_finder("Ana",workers_list)
worker_finder("Jason",workers_list)

'''33. Crea una función lambda que sume elementos correspondientes de dos listas dadas.'''
n_list1 = [1,2,3]
n_list2 = [4,5,6]
result = list(map(lambda x,y: x + y,n_list1,n_list2))
print(result)

'''34. Crea la clase Arbol , define un árbol genérico con un tronco y ramas como atributos. Los métodos disponibles son:
crecer_tronco , nueva_rama , crecer_ramas , quitar_rama e info_arbol . El objetivo es implementar estos métodos para
manipular la estructura del árbol.
Código a seguir:
1. Inicializar un árbol con un tronco de longitud 1 y una lista vacía de ramas.
2. Implementar el método crecer_tronco para aumentar la longitud del tronco en una unidad.
3. Implementar el método nueva_rama para agregar una nueva rama de longitud 1 a la lista de ramas.
4. Implementar el método crecer_ramas para aumentar en una unidad la longitud de todas las ramas existentes.
5. Implementar el método quitar_rama para eliminar una rama en una posición específica.
6. Implementar el método
info_arbol para devolver información sobre la longitud del tronco, el número de ramas y las longitudes de las
mismas.
'''

class Arbol:
    def __init__(self,tronco = 1):
        self.tronco = tronco
        self.ramas = []

    def crecer_tronco(self):
        self.tronco += 1

    def nueva_rama(self,amount=1):
        for i in range(amount):
            self.ramas.append(1)

    def crecer_ramas(self):
        self.ramas = [rama + 1 for rama in self.ramas]

    def quitar_rama(self,index):
        if 0 <= index < len(self.ramas):
            self.ramas.pop(index)
        else:
            print(f"{index} no es un indice de rama válido")

    def info_arbol(self):
        print(f"La altura del tronco del arbol es de: {self.tronco}, la cantidad de ramas es de {len(self.ramas)} y la longitud de cada rama es {self.ramas}")
    

'''Caso de uso:
1. Crear un árbol.'''

Almendro = Arbol(1)

'''2. Hacer crecer el tronco del árbol una unidad.'''

Almendro.crecer_tronco()

'''3. Añadir una nueva rama al árbol.'''

Almendro.nueva_rama()

'''4. Hacer crecer todas las ramas del árbol una unidad.'''

Almendro.crecer_ramas()

'''5. Añadir dos nuevas ramas al árbol.'''

Almendro.nueva_rama(2)

'''6. Retirar la rama situada en la posición 2.'''

Almendro.quitar_rama(2)

'''7. Obtener información sobre el árbol.'''

Almendro.info_arbol()

'''36. Crea la clase UsuarioBanco ,representa a un usuario de un banco con su nombre, saldo y si tiene o no cuenta
corriente. Proporciona métodos para realizar operaciones como retirar dinero, transferir dinero desde otro usuario y
agregar dinero al saldo.
Código a seguir:
1. Inicializar un usuario con su nombre, saldo y si tiene o no cuenta corriente mediante True y False .
2. Implementar el método retirar_dinero para retirar dinero del saldo del usuario. Lanzará un error en caso de no
poder hacerse.
3. Implementar el método transferir_dinero para realizar una transferencia desde otro usuario al usuario actual.
Lanzará un error en caso de no poder hacerse.
4. Implementar el método agregar_dinero para agregar dinero al saldo del usuario.
'''

class UsuarioBanco:
    def __init__(self,nombre,saldo,cuenta_corriente):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente
    
    def retirar_dinero(self,dinero_retirar):
        if dinero_retirar > self.saldo:
            print("Saldo insuficiente")
            return
        self.saldo -= dinero_retirar
        return self.saldo
    
    def transferir_dinero(self,cantidad,usuario_recibe):
        if cantidad > self.saldo:
            print("Saldo insuficiente para transferir")
            return
        self.saldo -= cantidad               # resta la cantidad al saldo del usuario actual
        usuario_recibe.saldo += cantidad    # suma la cantidad al saldo del  usuario que recibe
        print(f"{self.nombre} transfirió {cantidad} a {usuario_recibe.nombre}")
        return self.saldo
    
    def agregar_dinero(self,dinero_agregar):
        self.saldo += dinero_agregar
        return self.saldo 
    
'''Caso de uso:
1. Crear dos usuarios: "Alicia" con saldo inicial de 100 y "Bob" con saldo inicial de 50, ambos con cuenta corriente.'''

Alicia = UsuarioBanco("Alicia",100,True)
Bob = UsuarioBanco("Bob",50,True)

'''2. Agregar 20 unidades de saldo de "Bob".'''

Bob.agregar_dinero(20)

'''3. Hacer una transferencia de 80 unidades desde "Bob" a "Alicia".'''

Bob.transferir_dinero(80,Alicia)


'''4. Retirar 50 unidades de saldo a "Alicia".'''

Alicia.retirar_dinero(50)

'''37. Crea una función llamada procesar_texto que procesa un texto según la opción especificada: contar_palabras ,
reemplazar_palabras , eliminar_palabra . Estas opciones son otras funciones que tenemos que definir primero y llamar dentro
de la función procesar_texto .
Código a seguir:
1. Crear una función contar_palabras para contar el número de veces que aparece cada palabra en el texto. Tiene
que devolver un diccionario.
2. Crear una función reemplazar_palabras para remplazar una palabra_original del texto por una palabra_nueva . Tiene
que devolver el texto con el remplazo de palabras.
3. Crear una función eliminar_palabra para eliminar una palabra del texto. Tiene que devolver el texto con la palabra
eliminada.
4. Crear la función procesar_texto que tome un texto, una opción(entre "contar", "reemplazar", "eliminar") y un
número de argumentos variable según la opción indicada.
'''

def contar_palabras(text):
    text_as_list = text.split() #convierte la cadena de tetxo en una lista
    frecuency = {} #diccionario vacío donde se almacenará el conteo de letras.

    for i in text_as_list: #i = letra del tetxo
        if i != " ": #ignora los espacios
            if i in frecuency:
                frecuency[i] += 1
            else:
                frecuency[i] = 1
    return frecuency    

def reemplazar_palabras(index,text):
    text_as_list = text.split()
    text_as_list[index] = "reemplazo"
    return " ".join(text_as_list)

def eliminar_palabra(index_delete,text):
    text_as_list = text.split()
    del text_as_list[index_delete]
    return " ".join(text_as_list)

def procesar_texto(funcion,*args):
    if funcion == "contar":
        return contar_palabras(*args)
    elif funcion == "reemplazar":
        return reemplazar_palabras(*args)
    elif funcion == "eliminar":
        return eliminar_palabra(*args)
    else:
        print(f"Función {funcion} no reconocida")

'''Caso de uso:
Comprueba el funcionamiento completo de la función procesar_texto'''

text = "una persona es una persona hasta que deja de ser una persona"

print(procesar_texto("contar",text))
print(procesar_texto("reemplazar",4,text))
print(procesar_texto("eliminar",11,text))

'''38. Genera un programa que nos diga si es de noche, de día o tarde según la hora proporcionada por el usuario.'''
from datetime import datetime, time

user_input = input("Introduzca qué hora es, por ejemplo 16:20:20: ")
user_time = datetime.strptime(user_input, "%H:%M:%S").time()

if time(7,0,0) <= user_time <= time(12,0,0):
    print("Es de día")
elif time(12,0,1) <= user_time <= time(21,0,0):
    print("Es por la tarde")
else:
    print("Es de noche")

'''39. Escribe un programa que determine qué calificación en texto tiene un alumno en base a su calificación numérica.
Las reglas de calificación son:
- 0 - 69 insuficiente
- 70 - 79 bien
- 80 - 89 muy bien
- 90 - 100 excelente'''
try:
    print("¿Qué nota has sacado?: ")
    calification = int(input())

    if calification >= 0 and calification <= 69:
        print(f"Tu nota, {calification}, es insuficiente, estudia mas")
    elif calification >= 70 and calification <= 79:
        print(f"Tu nota, {calification}, esta bien, pero estudia mas")
    elif calification >= 80 and calification <= 89:
        print(f"Tu nota, {calification}, esta muy bien, pero no lo suficiente, estudia mas")
    elif calification >= 90 and calification <= 100:
        print(f"Tu nota, {calification}, es excelente, pero no te confíes")

    else:
        print(f"{calification} no es un valor aceptado")
except ValueError:
    print("Introduce un valor aceptado")

'''40. Escribe una función que tome dos parámetros: figura (una cadena que puede ser "rectangulo" , "circulo" o
"triangulo" ) y datos (una tupla con los datos necesarios para calcular el área de la figura).'''
import math

def geometric_figure(figure,data):
    if figure.lower() == "rectangulo":
        base, height = data
        return print(f"La figura {figure} tiene un area de: {base * height}")
    elif figure.lower() == "triangulo":
        base, height = data
        return print(f"La figura {figure} tiene un area de: {(base * height) / 2}")
    elif figure.lower() == "circulo":
        ratio, = data
        return print(f"La figura {figure} tiene un area de: {math.pi * ratio**2}")
    else:
        return "Figura no reconocida"


geometric_figure("rectangulo", (4,5))  
geometric_figure("triangulo", (4,5))    
geometric_figure("circulo", (3,))

'''41. En este ejercicio, se te pedirá que escribas un programa en Python que utilice condicionales para determinar el
monto final de una compra en una tienda en línea, después de aplicar un descuento. El programa debe hacer lo
siguiente:
1. Solicita al usuario que ingrese el precio original de un artículo.
2. Pregunta al usuario si tiene un cupón de descuento (respuesta sí o no).
3. Si el usuario responde que sí, solicita que ingrese el valor del cupón de descuento.
4. Aplica el descuento al precio original del artículo, siempre y cuando el valor del cupón sea válido (es decir, mayor
a cero). Por ejemplo, descuento de 15€.
5. Muestra el precio final de la compra, teniendo en cuenta el descuento aplicado o sin él.
6. Recuerda utilizar estructuras de control de flujo como if, elif y else para llevar a cabo estas acciones en tu
programa de Python.'''       
try:
    print("Introduce el precio del producto: ")
    price = int(input())

    print("¿Dispone de un cupón de descuento? Responda si/no: ")
    cupon = (input())
    cupon = cupon.lower()
    total_price = price
    if cupon == "si":
        print("Introduce el valor del descuento: ")
        cupon_value = int(input())
        print("Descuento aplicado")
        total_price = price - cupon_value
        
    elif cupon == True and cupon >= price:
        print("Cupón no válido para este producto")
    elif cupon == "no":
        cupon = False
        total_price = price
    else:
        print("Responda si o no")
    
    print(f"El precio final de su producto es {total_price}")

except ValueError:
    print("Introduce los valores requeridos")