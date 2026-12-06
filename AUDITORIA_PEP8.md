# Auditoría de estilo y correcciones PEP 8

## Criterios aplicados

| Criterio | Ajuste aplicado |
|---|---|
| Indentación | Se utilizan cuatro espacios por nivel. |
| Nombres | Variables y funciones usan `snake_case`; constantes usan mayúsculas. |
| Longitud y legibilidad | Se separan instrucciones y se evitan líneas innecesariamente extensas. |
| Funciones | Se divide la lógica en funciones con una responsabilidad clara. |
| Documentación | Se agregan docstrings en módulos y funciones. |
| Ejecución | Se utiliza `if __name__ == "__main__":` como punto de entrada. |
| Acceso a datos | En el diccionario Modbus se emplea `.get()` para consultas tolerantes a campos ausentes. |

## Observaciones por tarea

### Tarea 2
Se corrigió la indentación, se organizaron las condiciones con `if/elif/else`,
se reemplazó la comparación extensa del rango por `2.0 <= presion <= 4.5`
y se encapsuló la simulación en una función.

### Tarea 3
Se normalizaron los nombres, se conservó un diccionario anidado consistente,
se eliminaron las claves duplicadas del ejemplo defectuoso, se corrigieron
comas y llaves, y se separaron búsqueda, presentación y ejecución principal.

### Tarea 4
Se eliminó la copia completa del historial mediante `.copy()`. La función
recibe el historial como parámetro y agrega la nueva lectura directamente
con `.append()`, evitando el uso de una variable global.

## Nota sobre las evidencias

Esta auditoría describe los cambios realizados en los archivos del repositorio.
Las capturas de ejecución deben obtenerse ejecutando los scripts en el equipo
del estudiante. Los commits deben registrarse en GitHub al subir los archivos.
