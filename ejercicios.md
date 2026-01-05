# 🐍 50 Ejercicios Python - Entrevistas Técnicas Reales

Ejercicios prácticos y tradicionales que **realmente aparecen en entrevistas** de trabajo.

---

## 📚 Nivel Básico (1-15): Strings y Listas

### 1. Invertir una cadena
Escribe una función que invierta una cadena sin usar slicing `[::-1]`.

### 2. Contar vocales
Cuenta cuántas vocales hay en una cadena.

### 3. Es palíndromo
Verifica si una palabra es palíndromo (se lee igual al revés).

### 4. Primer carácter no repetido
Encuentra el primer carácter que no se repite en una cadena.

### 5. Contar palabras
Cuenta cuántas palabras hay en una frase.

### 6. Mayúsculas y minúsculas
Convierte la primera letra de cada palabra a mayúscula.

### 7. Eliminar espacios duplicados
Remueve espacios extra de una cadena.

### 8. Buscar substring
Verifica si una subcadena existe en otra cadena.

### 9. Suma de lista
Suma todos los números de una lista sin usar `sum()`.

### 10. Máximo y mínimo
Encuentra el número mayor y menor de una lista sin usar `max()` ni `min()`.

### 11. Promedio de lista
Calcula el promedio de números en una lista.

### 12. Números pares
Filtra solo los números pares de una lista.

### 13. Eliminar duplicados
Remueve elementos duplicados de una lista manteniendo el orden.

### 14. Contar ocurrencias
Cuenta cuántas veces aparece un elemento en una lista.

### 15. Lista invertida
Invierte una lista sin usar `reverse()` o slicing.

---

## 🔧 Nivel Intermedio (16-30): Algoritmos Comunes

### 16. Fibonacci
Genera la secuencia de Fibonacci hasta n términos.

### 17. Factorial
Calcula el factorial de un número.

### 18. Número primo
Verifica si un número es primo.

### 19. FizzBuzz
Imprime números del 1 al 100: "Fizz" si es múltiplo de 3, "Buzz" si es de 5, "FizzBuzz" si es de ambos.

### 20. Anagramas
Verifica si dos palabras son anagramas.

### 21. Ordenar lista
Implementa bubble sort para ordenar una lista.

### 22. Buscar en lista
Implementa búsqueda lineal para encontrar un elemento.

### 23. Segunda posición mayor
Encuentra el segundo número más grande de una lista.

### 24. Rotar lista
Rota los elementos de una lista n posiciones a la derecha.

### 25. Merge de listas
Combina dos listas ordenadas en una sola lista ordenada.

### 26. Números faltantes
Encuentra los números faltantes en un rango del 1 al n.

### 27. Par suma objetivo
Encuentra dos números en una lista que sumen un valor objetivo.

### 28. Frecuencia de caracteres
Cuenta la frecuencia de cada carácter en una11 cadena.

### 29. Subcadena más larga
Encuentra la subcadena más larga sin caracteres repetidos.

### 30. Validar paréntesis
Verifica si los paréntesis en una expresión están balanceados.

---

## 🚀 Nivel Avanzado (31-42): Estructuras de Datos

### 31. Aplanar lista anidada
Convierte una lista anidada en una lista plana.

### 32. Agrupar anagramas
Agrupa palabras que son anagramas entre sí.

### 33. Intersección de listas
Encuentra elementos comunes entre dos listas.

### 34. Producto de array excepto self
Para cada posición, calcula el producto de todos los demás números.

### 35. Subarray con suma máxima
Encuentra el subarray contiguo con la suma más grande (Kadane's Algorithm).

### 36. Matriz transpuesta
Transpone una matriz (intercambia filas por columnas).

### 37. Matriz espiral
Imprime una matriz en forma de espiral.

### 38. Rotar matriz 90 grados
Rota una matriz 90 grados en sentido horario.

### 39. Merge intervals
Combina intervalos superpuestos en una lista.

### 40. Encontrar duplicados
Encuentra todos los duplicados en una lista.

### 41. Longest Common Prefix
Encuentra el prefijo común más largo en un array de strings.

### 42. Group by
Agrupa elementos de una lista según un criterio.

---

## 🎯 Nivel Experto (43-50): Programación Orientada a Objetos

### 43. Clase Stack (Pila)
Implementa una pila con métodos `push()`, `pop()`, `peek()`, `is_empty()`.

### 44. Clase Queue (Cola)
Implementa una cola con métodos `enqueue()`, `dequeue()`, `front()`, `is_empty()`.

### 45. Clase LinkedList
Implementa una lista enlazada con métodos `insert()`, `delete()`, `search()`.

### 46. Clase Calculadora
Crea una calculadora con operaciones básicas y un historial de operaciones.

### 47. Clase BankAccount
Simula una cuenta bancaria con depósito, retiro, y consulta de saldo.

### 48. Clase Carrito de Compras
Implementa un carrito que agregue/quite productos y calcule el total.

### 49. Clase HashTable
Implementa una tabla hash simple con métodos `put()`, `get()`, `remove()`.

### 50. Sistema de Gestión de Estudiantes
Crea un sistema completo con clases `Estudiante`, `Curso`, y `Universidad` que permita:
- Agregar/eliminar estudiantes
- Inscribir estudiantes en cursos
- Calcular promedios
- Generar reportes

---

## 💡 Consejos para Entrevistas

### Antes de Codificar:
1. **Clarifica el problema**: Haz preguntas sobre casos edge
2. **Piensa en voz alta**: Explica tu enfoque antes de escribir
3. **Considera casos límite**: Listas vacías, números negativos, etc.
4. **Analiza complejidad**: Piensa en Big O desde el inicio

### Durante el Código:
1. **Escribe código limpio**: Nombres descriptivos de variables
2. **Prueba con ejemplos**: Verifica con casos simples
3. **Maneja errores**: Valida entradas
4. **Comenta lo importante**: Explica lógica compleja

### Después de Codificar:
1. **Revisa tu código**: Busca bugs obvios
2. **Optimiza si es posible**: ¿Hay una forma más eficiente?
3. **Explica complejidad**: Tiempo y espacio
4. **Discute trade-offs**: Ventajas y desventajas de tu solución

---

## 📊 Complejidad Temporal Común

- **O(1)** - Constante: Acceso a array por índice
- **O(log n)** - Logarítmica: Búsqueda binaria
- **O(n)** - Lineal: Recorrer un array
- **O(n log n)** - Lineal logarítmica: Merge sort, Quick sort
- **O(n²)** - Cuadrática: Bubble sort, dos loops anidados
- **O(2ⁿ)** - Exponencial: Fibonacci recursivo sin memoización

---

## 🎓 Patrones Comunes en Entrevistas

### 1. Two Pointers (Dos Punteros)
Usado en: Palíndromos, par con suma objetivo, merge de listas

### 2. Sliding Window (Ventana Deslizante)
Usado en: Subcadena más larga, suma de subarray

### 3. Hash Map/Set
Usado en: Frecuencias, eliminar duplicados, anagramas

### 4. Stack/Queue
Usado en: Paréntesis balanceados, procesamiento en orden

### 5. Recursión
Usado en: Fibonacci, factorial, árbol de búsqueda

---

## 🔥 Preguntas Frecuentes en Entrevistas

**P: ¿Qué prefieres, recursión o iteración?**
R: Iteración es más eficiente en espacio, recursión es más clara para ciertos problemas.

**P: ¿Cómo manejas memoria en Python?**
R: Python tiene garbage collection automático, pero puedo usar generadores para datos grandes.

**P: ¿List vs Tuple?**
R: List es mutable (modificable), Tuple es inmutable (más rápido, usa menos memoria).

**P: ¿Dict vs Set?**
R: Dict almacena pares clave-valor, Set solo valores únicos. Ambos O(1) para búsqueda.

---

## 🚀 Estructura de Proyecto Recomendada

```
mi_solucion/
│
├── basico/
│   ├── strings.py
│   └── listas.py
│
├── intermedio/
│   ├── algoritmos.py
│   └── busqueda.py
│
├── avanzado/
│   └── estructuras.py
│
├── oop/
│   ├── stack_queue.py
│   ├── calculadora.py
│   └── sistema_completo.py
│
└── tests/
    └── test_todas_funciones.py
```

---

## ✅ Checklist para cada Ejercicio

- [ ] Entiendo completamente el problema
- [ ] Identifiqué casos edge
- [ ] Escribí la firma de la función con docstring
- [ ] Implementé la solución
- [ ] Probé con ejemplos básicos
- [ ] Probé con casos edge
- [ ] Analicé complejidad temporal
- [ ] Analicé complejidad espacial
- [ ] Refactoricé si es posible

---

## 🎯 ¡Éxito en tu Entrevista!

Recuerda: Es mejor una solución simple que funcione que una compleja con bugs. 
Comunica claramente tu proceso de pensamiento durante toda la entrevista.