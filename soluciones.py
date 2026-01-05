def funcionmax(n1,n2):
    if n1>n2:
        return n1
    elif n2>n1:
        return n2
    elif n1 == n2:
        return("son iguales")
    else:
        raise Exception("Algo ha salido mal")
    
#mayor de 3 numeros 
def funcionmax3(n1,n2,n3):
    n = funcionmax(n1,n2)
    n_final = funcionmax(n,n3)
    return n_final
 




#PREGUNTAS CON CLAUDE
### 1. Suma de dos números
def sumar_dos_numeros(n1, n2):
    return n1 + n2

### 2. Resta usando suma
def restar_usando_suma(n1,n2):
    return sumar_dos_numeros (n1,-n2)

### 3. Invertir cdena
def invertir_cadena(texto):
    palabra_invertida = ""
    for letra in texto:
        palabra_invertida = letra + palabra_invertida 
    return palabra_invertida

#contar vocales
def comtar_vocales(palabra):
    vocales = ["a","e","i","o","u","A","E","I","O","U"]
    contador = 0 
    for letra in palabra:
        if letra in vocales:
            contador +=1
    return contador

#es palindromo
def es_palinddromo(palabra):
    if palabra == invertir_cadena(palabra):
        return True
    else:
        return False
    

print (es_palinddromo("ronny"))

#Primer caracter no repetido
def primer_caracter_norepeat(palabra):
    frecuencia = {}
    for letra in palabra:
        if letra in frecuencia:
            frecuencia[letra] += 1
        else:
            frecuencia[letra] = 1
    for letra in palabra:
        if frecuencia[letra] == 1:
            return letra
        

#Contar Palabras
def contar_palabras(oracion):
    if not oracion:
        return 0 
    palabras = oracion.split()
    return len(palabras)

#Capitalize propio 
def capitalize2(oracion):
    palabras = oracion.split()
    resultados = []
    for palabra in palabras:
        if len(palabra) > 0 :
            inicials = palabra[0].upper()
            resto = palabra[:1].lower()
            resultados.append(inicials + resto)
        return " ".join(resultados)

def eliminar_espacios_duplicados(texto):
    palabras = texto.split()
    return " ".join(palabras)

### 9. Suma de lista
#Suma todos los números de una lista sin usar `sum()`.
numeros_ejemplo = [1,2,3,4,4,78]

def sumarnumeros(listas):
    suma = 0
    for x in listas:
        suma += x
    print(f'La suma de los numeros es {suma}')
    return(suma)
    
sumarnumeros([1,2,3,4,4,78])

### 10. Máximo y mínimo
#ncuentra el número mayor y menor de una lista sin usar `max()` ni `min()`.
def maxminlist():
    maximo = numeros_ejemplo[0] 
    minimo = numeros_ejemplo[0]
    for x in numeros_ejemplo:
        if x > maximo:
            maximo = x
        if x < minimo:
            minimo = x
    print(f'El numero mayor de tu lista es {maximo} y el numero menor es {minimo}')

maxminlist()

def promediolist(lista):
    sumatoria = sumarnumeros(lista)
    longuitud = len(lista)
    promedio = sumatoria / longuitud
    print(f'El promedio de tu lista es  {promedio} ')
    return promedio 

promediolist([1,2,3,4,5])

def ParesLista(lista):
    pares = []
    if not lista:
        print('No se encontro una lista para empezar a trabajar')
    for x in lista:
        if x % 2 == 0:
            pares.append(x)
    if len(pares) == 0 :
        print('No se han encontrado pares en tu lista')
    else:
        print(f'Los pares de tu lista son {pares}')

    return pares 
    
ParesLista([1,1,1])

### 13. Eliminar duplicados
#Remueve elementos duplicados de una lista manteniendo el orden.
def eliminarduplicados(lista):
    lista_unicos = []
    for x in lista:
        if x  not in lista_unicos:
            lista_unicos.append(x)

    print(f'Tu lista sin elementos repetidos es {lista_unicos}')
    return lista_unicos

eliminarduplicados([1,2,2,2,3,3,4,2,4,7,9])

### 14. Contar ocurrencias
#Cuenta cuántas veces aparece un elemento en una lista.
def contadorocurrencias(lista, buscado):
    if not lista and not buscado:
        print('Error, tu lista esta vacia o no has enviado un indice')
    cont = 0 
    for x in lista:
        if x == buscado:
            cont += 1
    print(f'Las veces que aparece tu indice {buscado} es de {cont}')
    return cont 
contadorocurrencias(['manzana', 'pera', 'manzana'], 'pera')

### 15. Lista invertida
#Invierte una lista sin usar `reverse()` o slicing.
def invertirlista(lista):
    new_List = []
    for x in lista[::-1]:
        new_List.append(x)
    print(new_List)
    return new_List
invertirlista([1,2,3,4])

### 16. Fibonacci
#Genera la secuencia de Fibonacci hasta n términos.
def fibonnaci(numero):
    secuencia = [0,1]
    while len(secuencia) < numero:
        siguiente = secuencia[-1] + secuencia [-2]
        secuencia.append(siguiente)
    print(f'Tu serie definida para {numero} es {secuencia}')
    return secuencia
fibonnaci(9)

### 17. Factorial
#Calcula el factorial de un número.
def factorialnumero(n):
    resultado = 1 
    proceso = []
    for x in range(n, 0, -1):
        resultado *= x
        proceso.append(str(x))
        operaciontexto = " x ".join(proceso)
    print(F'El factorial del numero {n} es {operaciontexto} = {resultado}')
    return resultado
factorialnumero(3)

### 18. Número primo
def numerosprimos(n):
    for x in range (2, int(n**0.5 + 1)):
        if n % x == 0:
            print('No es primo')
            return False
        else:
            print('es primo')
            return True
    
numerosprimos(7)

### 19. FizzBuzz
#Imprime números del 1 al 100: "Fizz" si es múltiplo de 3, "Buzz" si es de 5, "FizzBuzz" si es de ambos.
def fizzbuzz():
    for x in range(1,101,1):
        if x  % 3 == 0 and x  % 5 == 0:
            print(f"{x} FizzBuss")
        elif x % 3 == 0:
            print(f"{x} Fizz")
        elif x % 5 == 0:
            print(f"{x} Buzz") 
#fizzbuzz()
### 20. Anagramas
#Verifica si dos palabras son anagramas.
def anagramas(p1,p2):
    pala1 = sorted(list(p1.lower()))
    pala2 = sorted(list(p2.lower()))
    if pala1 == pala2:
        print('Son anagramas')
        return True
    else:
        print('no son anagramas')
        return False
anagramas('amor', 'roma')

### 21. Ordenar lista
#Implementa bubble sort para ordenar una lista.
def bubbleort(lista):
    n = len(lista)
    for x in range(n):
        for y in range(0, n - x -1):
            if lista[y] > lista[y+1]:
                lista[y], lista[y+1] = lista[y+1] , lista [y]
    print(lista)
    return lista 
bubbleort([9,8,2,2,1])

### 22. Buscar en lista
#Implementa búsqueda lineal para encontrar un elemento.
def buscadorlista(lista, buscadito):
    for x in range(len(lista)):
        if lista[x] == buscadito:
            print(f'Su resultado se encontro en la posicion {x}')
            return x
    print("No existe coincidencia")
    return False 
buscadorlista([1,2,3,4,5], 2)

### 23. Segunda posición mayor
#Encuentra el segundo número más grande de una lista.
def segundomayor(lista):
    mayor = float("-inf")
    segundomayor = float("-inf")
    for x in lista:
        if x > mayor:
            segundomayor = mayor
            mayor = x 
        elif mayor > x > segundomayor:
            segundomayor = x
    if segundomayor == float("-inf"):
        print('No existe un segundo o todos los numeros son iguales')
    else:   
        print(f'El segundo mayor es {segundomayor}')
    
segundomayor([1,2,3,4,5])
### 24. Rotar lista
#Rota los elementos de una lista n posiciones a la derecha.
def rotar_elementos(lista, pos):
    for x in range(pos):
        ultimo = lista.pop()
        lista.insert(0,ultimo)
    print(lista)
rotar_elementos([1,2,3,4], 2)
#numeros faltanes
def restantes(lista, n):
    faltan = []
    for x in range(1,n+1):
        if x not in lista:
            faltan.append(x)
    print(f"los numeros que faltan son {faltan}")
restantes([1,2,3,5,6,12], 80)


#Introduccion a clases 
