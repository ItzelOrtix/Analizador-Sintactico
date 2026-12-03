# Analizador sintáctico para un lenguaje de control de robots

Analizador sintáctico con interfaz gráfica, construido con PLY (Python Lex-Yacc). Revisa línea por línea un programa del lenguaje de control de robots y muestra en una tabla las líneas con errores de sintaxis.

Es la segunda parte del [Analizador léxico](https://github.com/ItzelOrtix/Analizador-lexico). Proyecto académico.

## Qué valida

La gramática acepta tres tipos de instrucción:

```
Robot r1                 # declaración de un robot
r1.iniciar()             # acción sin parámetro
r1.velocidad = 50        # asignación de un valor
```

- **Acciones sin parámetro:** `iniciar`, `detener`, `activar`, `mover`, `abrirGarra`, `cerrarGarra`, `repetir` y `finRepetir`.
- **Asignaciones:** `velocidad`, `base`, `cuerpo` y `garra`, con un número.

Cualquier otra combinación se reporta como sintaxis no reconocida, con su número de línea.

## Archivos

- `lexer.py`: tokens y palabras reservadas con `ply.lex`.
- `parser.py`: reglas de la gramática con `ply.yacc`.
- `main.py`: interfaz en Tkinter.
- `analizadorSintactico-codigo.py`: versión en un solo archivo.

## Cómo correrlo

```bash
pip install ply
python3 main.py
```

Requiere Python 3 con Tkinter.

## Derechos de autor

© 2026 Itzel Ortiz. Todos los derechos reservados. El código está publicado para que puedas revisarlo como parte de mi portafolio. No está permitido copiarlo, redistribuirlo ni usarlo, total o parcialmente, sin mi autorización por escrito.
