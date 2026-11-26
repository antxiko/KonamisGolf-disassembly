# Por dentro

## Empezar

Un desensamblado comentado de **Konami's Golf**, el RC-723 de Konami para MSX, un
cartucho de 16 KB que se mapea en la página 1 (0x4000–0x7FFF). Reensambla dando
la ROM exacta, byte a byte, y cada uno de sus 16.384 bytes está explicado.

### El cartucho no está aquí

Ningún repositorio distribuye el juego. Pon tu propio volcado en la raíz como
`golf.rom`, 16384 bytes, sha256

    6c539f0a4b46b3f723ded723a3bac036550e58385a6a9be73afb8ceb8c7ecae3

`make comprueba` lo verifica.

### Qué hace cada orden

    make            traza el flujo, arma el listado, lo reensambla y pasa los tests
    make verify     la prueba que decide: reensamblar tiene que devolver la ROM
    make sanity     que ni un byte quede sin explicar, y que ningún dato salga como código
    make densidad   cuánto está comentado, rutina a rutina
    make web        rehace esta web desde la ROM y las notas

### Cómo está montado

El listado no se edita a mano: `tools/mkasm.py` lo arma desde un trazado de flujo
y un fichero de notas ancladas a direcciones, así que los comentarios sobreviven
a un retrazado. El trazador sigue el flujo desde los puntos de entrada; los que
no puede deducir solo —el gancho de la interrupción, las tablas de saltos y las
rutinas a las que se llega por `push`/`ret`— van declarados en
`src/golf.entries`, cada uno con su motivo.

Las imágenes de esta web tampoco son capturas: se dibujan ejecutando en Python
los mismos descompresores que corre el Z80, leyendo los bytes del cartucho. Si un
rango o un formato estuvieran mal, saldría ruido en vez dlos campos.

## El cartucho

Konami's Golf es un **RC-723** de Konami, de 1985: 16 KB en la página 1, sin
cambio de banco.

### INIT no está donde suele

La cabecera `AB` declara sólo INIT, y lo pone en **0x4053**. En el resto de
cartuchos de la casa de esta época INIT va en 0x4010 — aquí 0x4010 es otra cosa:
**el manejador de la interrupción**, que INIT engancha en H.KEYI antes de
limpiar la RAM y colocar la pila. A partir de ahí el programa principal no hace
nada y todo el juego corre dentro de la interrupción de cada cuadro.

### No lleva la marca oculta de Konami

Konami escondió al final de muchos de sus cartuchos su número de catálogo y el
título en katakana; lo descubrió **Manuel Pazos**
([@ManuelPazosMSX](https://twitter.com/ManuelPazosMSX)), y el bloque vive en el
offset 0x3FF0.

**Éste no la lleva**, y se comprobó rastreando las 16.384 posiciones de la ROM,
no sólo el final, con un buscador validado antes contra cuatro cartuchos de la
misma familia que sí la llevan. La razón se ve en el volcado: la ROM llega
**llena de código hasta 0x7FFD** y sólo sobran dos bytes de relleno.

### La pantalla, del revés

SCREEN 2, pero con las tablas colocadas al contrario de lo habitual: los colores
en 0x0000, los patrones en 0x2000, los nombres en 0x3800 y los sprites en 0x1800
y 0x3B00. Los ocho registros del VDP salen de una tabla de la propia ROM, en
0x447A.

### El reparto de los 16 KB

| | bytes | |
|---|---|---|
| código trazado | 8.665 | 52,89 % |
| datos identificados | 7.719 | 47,11 % |
| **sin explicar** | **0** | **0,00 %** |

## El código

### Un bucle muerto, y toda la máquina en la interrupción

INIT (0x4053) pone un `0xC3` en H.KEYI y la dirección **0x4010** detrás, borra
los 0x7FE bytes de 0xE000 a 0xE7FF con un `ldir` y deja la pila justo debajo. A
partir de ahí el programa principal no hace nada: el juego entero corre dentro de
la interrupción de cada cuadro.

### Una rutina que lee su propio parámetro

0x4379 empieza con `ex (sp),hl`: coge la dirección de retorno —que apunta al byte
de después del CALL—, lee de ahí una palabra de dieciséis bits, y devuelve la
dirección ya avanzada para volver **detrás** del parámetro. O sea que el
parámetro va **pegado al CALL, dentro del flujo de código**.

Hay trece llamadas así, y las trece palabras apuntan dentro de la ROM. Este
detalle es el que hace que un desensamblador ingenuo se pierda: el primer
parámetro es 0x44E9, y su byte bajo, un `0xE9`, se lee como un `jp (hl)` que no
existe.

### El intérprete de guiones

Casi todo lo que se dibuja va comprimido y lo vuelca un mismo intérprete
(0x4380 / 0x4389). El formato, medido:

- cabecera de dos bytes con el destino, **byte alto primero**
- `0x01 rl` — UN byte con dos nibbles: el bajo dice cuántos bytes tiene el
  bloque y el alto cuántas veces se repite (un 0 vale por 256)
- `0x02..0x7F` — racha: repite el byte siguiente
- `0x81..0xFF` — literal: copia tantos bytes
- `0x80` — cambio de destino
- `0x00` — fin

Y hay una segunda puerta, en 0x601E, que lee **el mismo formato pero contra la
RAM**. Gracias a eso 0x5FE2 puede pintar un tile del campo y después el **mismo
tile espejado de izquierda a derecha** (0x5FFD), sin gastar un byte más de ROM.
No es una trasposición aunque lo parezca: el `inc hl` de 0x600E está fuera del
bucle de bits, así que las ocho vueltas de `rl (hl)` giran siempre el mismo
byte y lo que sale es esa fila con los bits del revés. El remate es que 0x6013
y 0x601B le ponen delante un `0x88` y detrás un `0x00`, con lo que la fila
espejada sale ya convertida en un guión de VRAM que pinta la misma rutina.

### Los hoyos

Dos tablas de nueve punteros, en 0x79BC y 0x79CE. La primera lleva a la cabecera
del hoyo y la segunda a su rejilla, pero no hace falta usar las dos: la cabecera
termina en un `0x80` cuyo destino es el principio de la rejilla.

Cada casilla de la rejilla es un código que se dibuja como un bloque de cuatro
tiles de ancho por dos o cuatro de alto, sobre un lienzo de 20 por 16 en RAM, en
cinco bandas de profundidad. Los códigos 0x01 a 0x28 van por unas tablas y los
0x29 a 0x34 por otras; el 0xEA es el tee, el 0xC4 el borde, y el 0x29 y el 0x2A
son el green. El tipo de terreno lo clasifica 0x5BF0 con unos umbrales, y es lo
que decide si el golpe sale a medias.

Y para poder mirar el hoyo desde cuatro ángulos, tres tablas de 48 códigos
(0x5471, 0x54A1 y 0x54D1) **giran los códigos de casilla**, y el juego mantiene
cuatro rejillas: una sin girar, dos giradas y una del revés.

## En el emulador

Los dibujos de esta web salen de la ROM, no del emulador. Pero **mirar una imagen
no basta para creérsela**: en esta serie se vuelca la VRAM de openMSX y se compara
byte a byte contra lo que monta el Python. Si cuadran, el formato está bien leído.

De este cartucho se volcaron **30 pantallas** —el título, el menú y los nueve
hoyos— y la comparación cubre **385.199 bytes**: los patrones y los colores de
las dos pantallas, los patrones de sprite, el plano del hoyo, su cabecera entera
y los ocho registros del VDP. Salen **cero diferencias**. La orden que lo hace
es

    python tools/graficos.py --comprueba golf.rom 0x4000 work/omsx

y la única casilla que hubo que darle es la del viento, que no está en la ROM:
la sortea `ld a,r`, así que se le pasan los valores que cada volcado tenía.

### Cargarlo

    openmsx -machine Philips_VG_8020 -cart golf.rom

### Los guiones de medida

En `tools/` hay guiones de TCL para openMSX que sirven para comprobar, no para
ilustrar: vuelcan los 16 KB de VRAM y los registros del VDP, y salen solos con un
perro guardián de tiempo real para que un guión roto no deje el emulador colgado.

Dos cosas aprendidas a base de perder tiempo, por si escribes los tuyos: en TCL no
pongas comillas anidadas dentro de una cadena (usa `{VDP regs}`), y **no pongas
puntos de ruptura que disparen en cada fotograma** dentro de rutinas de dibujo,
porque ahogan al emulador y no llega ni a arrancar la partida.

## Código compartido con otros cartuchos de Konami

Este desensamblado se ha comparado, instrucción por instrucción, con
todos los demás de Konami de la serie. Cuenta un bloque cuando las
mismas instrucciones, al menos seis desde una etiqueta hasta su `ret`
o su salto sin condición, están en los dos cartuchos; las direcciones
no se miran, porque cambian de un cartucho a otro. De los otros 57,
**32** tienen al menos un bloque en común con este; estos son los
que más comparten:

| Cartucho | Bloques | Instrucciones | Por ejemplo (aquí = allí) |
|---|---:|---:|---|
| [Konami's Baseball](https://antxiko.github.io/KonamisBaseball-disassembly/es/) | 34 | 552 | `corre_el_canal_nota_larga` (0x7449) = `lee_una_nota_larga` |
| [Konami's Tennis](https://antxiko.github.io/KonamisTennis-disassembly/es/) | 25 | 405 | `corre_el_canal_nota_larga` (0x7449) = `manda_de_la_melodia` |
| [Hyper Olympic 1](https://antxiko.github.io/HyperOlympic1-disassembly/es/) | 20 | 279 | `titulo_espera` (0x4110) = `SUBE_EL_ROTULO` |
| [Hyper Olympic 2](https://antxiko.github.io/HyperOlympic2-disassembly/es/) | 19 | 227 | `replica_los_tercios` (0x4322) = `COPIA_VRAM_A_VRAM` |
| [Hyper Sports 1](https://antxiko.github.io/HyperSports1-disassembly/es/) | 5 | 58 | `arranca_el_sonido_repite` (0x7318) = `SUMA_BONUS_7BFC` |
| [Magical Tree](https://antxiko.github.io/MagicalTree-disassembly/es/) | 5 | 65 | `corre_el_canal_nota` (0x73E9) = `lee_la_nota_de_la_partitura` |
| [Konami's Ping Pong](https://antxiko.github.io/KonamisPingPong-disassembly/es/) | 5 | 49 | `toca_el_mezclador` (0x7333) = `pon_el_mezclador` |

La matriz entera, los 58 cartuchos entre sí, está en
[Las rutinas](https://antxiko.github.io/MSX-disassembly-database/es/LAS-RUTINAS.html) de la base de datos de la
serie, con el método y el programa que la mide.
