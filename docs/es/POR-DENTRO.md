# Por dentro

## Empezar

Para reproducir este desensamblado hace falta Python 3 (con Pillow para las
imágenes), GNU make y [Pasmo](https://pasmo.speccy.org/). La imagen del
cartucho **no viaja en este repositorio**: cada cual pone la suya.

```
kingkong2.rom    131.072 bytes
sha256           9c42a0b4d4219176e0e894c434deb0b479cde3ce9edbd9e99395a8baae6c01d6
```

Con el fichero en la raíz del repositorio:

```
make            # listado, verificación, coherencia y tests
```

### Qué hace cada paso

| orden | qué hace |
|---|---|
| `make comprueba` | comprueba el sha256 de la ROM |
| `make semillas` | traza el cartucho entero y saca las entradas de cada banco |
| `make listado` | genera los dieciséis `.asm` desde el binario, las notas y las semillas |
| `make verify` | reensambla cada banco y la ROM entera, y compara los sha256 |
| `make sanity` | comprueba que no queda un solo byte sin asignar a código o a datos |
| `make test` | los tests |
| `make densidad` | cuántas instrucciones llevan comentario, rutina a rutina |
| `make web` | genera las páginas HTML y comprueba los enlaces |

`make verify` es el que decide: tiene que acabar con
`OK: la ROM entera reproducible byte a byte`.

Las imágenes de `docs/imagenes/` las dibujan las herramientas de `tools/`
desde la ROM: `titulo.py`, `mapa.py` y `marcas.py`, `figuras.py`, `jefes.py`
y `objetos.py`. `coteja.py` las compara con los volcados de openMSX, que no
viajan en el repositorio: se hacen con los lanzadores de
[En el emulador](POR-DENTRO.html).

### Dónde está cada cosa

- `src/kingkong2_pNN.asm`: el listado, uno por banco. **Se genera**: no se
  edita a mano.
- `src/pNN.notes`: las etiquetas (`L`), los comentarios de línea (`C`), los
  rangos de datos (`D`) y los encabezados de rutina (`B`). Esto **sí** se
  edita. Tiene tres secciones: la escrita a mano, la de `tools/bloques.py`
  (los datos que lee el código) y la de `tools/anota.py` (comentarios que se
  deducen de las tablas: la RAM, los campos de la ficha de cada enemigo, las
  llamadas entre bancos).
- `src/semillas.txt` y `src/tablas.txt`: las entradas de código que el
  trazador no encuentra solo (saltos por tabla, direcciones que se meten en la
  pila).
- `tools/`: el trazador del cartucho entero (`bancos.py`), el generador del
  listado (`mkasm.py`) y las herramientas que dibujan y cotejan.
- `docs/`: esta web, en inglés en la raíz y en castellano en `docs/es/`.

## El cartucho

| | |
|---|---|
| título | *King Kong 2: Yomigaeru Densetsu* (キングコング2 甦る伝説, Konami, 1986) |
| número | RC-745 |
| máquina | MSX2 (V9938), SCREEN 5 |
| tamaño | 131.072 bytes: 16 bancos de 8 KB |
| mapper | Konami sin SCC (Konami4) |
| sonido | PSG, tres canales |
| sha256 | `9c42a0b4d4219176e0e894c434deb0b479cde3ce9edbd9e99395a8baae6c01d6` |

Es **MSX2** aunque no lo parezca a primera vista: p00:46DD espera el bit CE
del registro de estado 2 y p00:4706 lanza órdenes del VDP (LINE, HMMV, HMMM,
LMMM, PSET). En una máquina MSX1 se queda esperando en ese bucle.

### El mapper

El banco 0 está **fijo** en 0x4000-0x5FFF. Los otros tres huecos se eligen
escribiendo el número de banco en 0x6000, 0x8000 y 0xA000, y aquí **siempre
de tres en tres**: p00:42C6 tiene cinco puertas (1-2-3, 4-5-6, 7-8-9,
10-11-12 y 13-14-15). Por eso cada banco va siempre al mismo hueco, que
decide el resto de dividir su número entre tres:

| hueco | bancos |
|---|---|
| 0x4000 (fijo) | 0 |
| 0x6000 | 1, 4, 7, 10, 13 |
| 0x8000 | 2, 5, 8, 11, 14 |
| 0xA000 | 3, 6, 9, 12, 15 |

Las copias de lo que hay puesto van en 0xF0F1-0xF0F3, y 0xF0F6 guarda un
banco de **reserva** para 0xA000: 76 puentes del banco 0 son `call X` /
`jp 0x4215`, y 0x4215 devuelve ese banco al acabar.

### Qué hay en cada banco

Nueve bancos llevan código; siete son solo datos.

| banco | qué lleva |
|---|---|
| 0 | el arranque, la interrupción, las órdenes del VDP, cómo se monta una pantalla, los sprites, las fichas de enemigos, los jefes que se suben a pelo |
| 1 | los estados del juego, el teclado y el mando, Mitchel, los objetos, la música de cada zona, quién habla |
| 2 | el motor de las conversaciones, el decorado que cambia, la figura que sigue a Mitchel y la mitad de los enemigos |
| 3 | la otra mitad de los enemigos, lo que tiran y lo que sueltan al morir |
| 4 | el reproductor de sonido y sus pistas; los planos de las pantallas partidas |
| 5 | patrones de sprite de los enemigos (RLE) y la fuente de letras (p05:9F99) |
| 6 | la entrada en la isla, los tres finales, el título, los pasadizos y los planos alternos |
| 7, 8 | qué juego de dibujos lleva cada pantalla, las paletas, los bloques de 4 × 4 dibujos y los iconos de los objetos (p07:630A) |
| 9 | los golpes y el daño, la experiencia, las vecinas de cada pantalla (p09:B1C5) y el decorado que se quita |
| 10, 11 | el mapa del exterior (25 bloques por pantalla, p10:6000) y dibujos de 8 × 8 |
| 12 | lo que hace cada línea de conversación, sus textos y la ventana de objetos |
| 13 | las poses de Mitchel, los enemigos de cada pantalla y los gráficos de los jefes-sprite |
| 14 | las figuras de los jefes que se pintan con el VDP |
| 15 | los nombres de objetos y enemigos, el decorado que se deshace a puntos |

### La VRAM

SCREEN 5, 256 × 212 a 16 colores. La **página 0** es la que se ve; la
**página 1** es el almacén:

- las líneas 0-63, la hoja de 256 dibujos de 8 × 8 de la pantalla (su juego
  de dibujos, p00:4A7B);
- las letras de la fuente, en dos colores;
- desde la línea 0x70 (VRAM 0xB800), los 38 iconos de los objetos;
- desde la línea 0xA8, las figuras de los jefes que no son sprites;
- las tablas de sprites en 0xF400 (colores), 0xF600 (atributos) y 0xF800
  (patrones).

### La RAM que importa

| dirección | qué es |
|---|---|
| 0xC100 / 0xC101 | el estado del juego y su paso |
| 0xC125 | la pantalla |
| 0xC131 | el plano (0, el exterior; en las pantallas partidas, el alterno) |
| 0xC127 | DAYS |
| 0xC129 | LIFE |
| 0xC12B | EXP |
| 0xC12E | LEVEL |
| 0xC12F | MP |
| 0xC135 | GOLD |
| 0xC140 / 0xC141 | SHOT1 (el arma) y SHOT2 (el objeto) |
| 0xC16E | las veces que se ha continuado |
| 0xC300-0xC306 | Mitchel: estado, y, x, dirección |
| 0xC400 | los objetos del suelo (4 fichas) |
| 0xC500 | el decorado que se puede quitar (3 fichas) |
| 0xC600 | la figura que sigue a Mitchel |
| 0xC800 | lo que se empuja |
| 0xD000 | las 13 fichas de enemigos, de 0x80 bytes |
| 0xDE00, 0xDF00 | los jefes muertos y los enemigos muertos alrededor |

## El código

### Todo corre en la interrupción

El cartucho engancha H.TIMI a **p00:4229**, que corre una vez por cuadro:
primero el sonido, con los bancos 4 y 5 puestos (p04:6228), y luego el juego
(p01:65C2): sube el contador de cuadros (0xC103) y reparte por el estado.

### El despachador

p00:425F es el despachador de Konami: la tabla de destinos va **pegada detrás
del `call`**. Saca de la pila la dirección de vuelta, que es la base de la
tabla, y salta al destino número A. p00:4260 hace lo mismo con la tabla en HL.
El listado marca cada una de esas tablas como datos y nombra sus destinos.

### Los estados del juego

0xC100 es el estado y 0xC101 su paso (tabla de p01:65D6): el logotipo de
Konami que se destapa, la demostración, el título, la partida, el GAME OVER
con su CONTINUE (F5), la pausa y el final (p06:A6CF). La partida en sí
(p00:5C05) reparte otra vez por 0xC201: jugando, cambiando de pantalla, en
una conversación, el durián&hellip;

### Una pantalla

Al entrar en una pantalla (0xC125), p00:4A7B elige su **juego de dibujos**
(un nibble por pantalla en p07:6009, o por plano en p07:6000) y sube a la
hoja de la página 1 lo que dice su lista. El mapa son **5 × 5 bloques** de
4 × 4 dibujos (p10:6000, o p04:7E76 en los planos alternos); p00:4EE7 copia
los 20 × 20 dibujos a la página 0 con HMMM desde (8, 8). Luego la paleta,
los sprites de la pantalla (p00:4CB3), los enemigos (la lista de p13:6000) y
lo que se pinta encima: la estatua, los jefes, el decorado que se puede quitar.

Doce pantallas están **partidas**: p06:BEC5 enseña un plano u otro según el
lado en que esté Mitchel (0xC131).

### Mitchel

Su estado es 0xC300 (tabla de p01:6D3C): 0 quieto, 1-4 andando arriba, abajo,
a la izquierda y a la derecha, 5 el golpe, 6 dando vueltas, 7 lanzando. Anda
de casilla en casilla de 8 puntos (p01:6F17); en el agua del juego de dibujos
4, sin los zuecos, a medio paso (p01:6F00). Es dos sprites de 16 × 16 superpuestos; su pose sale cada cuadro de un
RLE de p13:7D9B.

### Los enemigos

Trece fichas de 0x80 bytes en 0xD000. El tipo va en ix+0: p01:6885 dice qué
rutina corre cada cuadro y p00:5B1E qué hace al crearse. Casi todos van por
pasos (ix+1) con el despachador. Del ix+0x12 en adelante cada tipo usa la
ficha a su manera; `tools/anota.py` sabe qué es cada campo en el código de
cada enemigo y lo comenta.

Lo que se tira (piedras, bolas, el boomerang) son otras fichas, las figuras
0x81-0x91 (p01:7077). Al morir, p03:B9E6 decide qué suelta cada tipo, con una
cuenta propia en 0xDFC0-0xDFDB.

### El sonido

p04:6032 recibe el sonido: menos de 0x80, un efecto, que va por el canal C
del PSG y se lo quita a la música mientras suena; de 0x80 a 0x8D, una de las
14 piezas, con una pista por canal (p04:66D8). 0xFD pausa (y toca una
musiquilla), 0xFE devuelve la música y 0xFF la funde. Las pistas son bytes de
nota, silencio, tempo, octava, volumen, envolvente, saltos, llamadas y
repeticiones (p04:638A).

### Cómo está hecho el listado

`tools/bancos.py` traza el cartucho entero siguiendo los cambios de banco, el
despachador y los puentes. `tools/mkasm.py` escribe cada banco con su `org`,
sus etiquetas y sus comentarios, sacados de `src/pNN.notes`. El 100 % de los
131.072 bytes está asignado a código (37.983) o a datos (93.089), y el 40,1 %
de las 18.093 instrucciones lleva comentario, sin ninguna rutina por debajo
del 10 %.

## En el emulador

Lo que se dibuja en esta web está cotejado contra **openMSX** con una máquina
MSX2 japonesa (`C-BIOS_MSX2_JP`, y `-romtype Konami` detrás del `-cart`).
Las sondas son guiones Tcl que ponen el cartucho donde hace falta tocando la
RAM y vuelcan la VRAM, la RAM, la paleta y los registros del VDP. Se lanzan
**de una en una**.

### Las sondas

| sonda | qué hace | lanzador |
|---|---|---|
| `omsx_vuelca.tcl` | vuelca en los segundos que se le digan: el logotipo de Konami y el título | `lanza_vuelca.sh` |
| `omsx_pantallas.tcl` | pone cada pantalla en 0xC125 con 0xC201 = 1 y vuelca la VRAM | `lanza_pantallas.sh` |
| `omsx_salidas.tcl` | deja a Mitchel pegado a un borde y apunta a qué pantalla llega | `lanza_salidas.sh` |
| `omsx_enemigos.tcl` | 13 fichas, sprites y colores, muestra a muestra, pantalla a pantalla | `lanza_enemigos.sh` |
| `omsx_lecturas.tcl` | quién lee cada byte del cartucho, con qué banco puesto | `lanza_lecturas.sh` |
| `omsx_truco.tcl` | el truco del nivel: TAB y una F al empezar | `lanza_truco.sh` |

```
KK_OUT=work/truco KK_FILA=7 KK_MASCARA=0x01 \
openmsx -machine C-BIOS_MSX2_JP -cart kingkong2.rom -romtype Konami \
        -script tools/omsx_truco.tcl
```

### Los cotejos

`tools/coteja.py` compara lo dibujado desde la ROM con los volcados. Resultado
actual:

| prueba | qué compara | resultado |
|---|---|---|
| `titulo` | el logotipo de Konami (170 × 56 de la página 1) y el título (la página 0 entera), con los 16 colores | 0 puntos distintos |
| `pantallas` | los 160 × 160 puntos de cada pantalla y su paleta | 94 de 140 idénticas; en casi todas las demás la diferencia es lo que el juego pinta **encima** del mapa (objetos, jefes, la barca); en ocho cambia algún color de la paleta, y en cuatro (0x48, 0x4A, 0x5F y 0x6F) no casa casi nada y está por mirar |
| `objetos` | los 38 iconos que p00:4AED sube a 0xB800 | 222 volcados: 182 idénticos y 40 con la misma caja de la página 1 pisada por otra cosa (ver [Preguntas abiertas](CURIOSIDADES.html)) |
| `tools/jefes.py` | lo que sube p00:4BD0 en las siete pantallas de jefe | 0 bytes distintos |
| salidas | las vecinas de p09:B1C5, sacando a Mitchel por los bordes | 9 de 9 |
| truco | LEVEL con TAB+F1 y TAB+F4 | 10 y 40, como dice p01:67F3 |

### Trucos para verlo

- La pantalla va en 0xC125; con 0xC201 = 1 el juego la carga.
- Mitchel: 0xC303 es su y, 0xC305 su x.
- LEVEL es 0xC12E (BCD), LIFE 0xC129, GOLD 0xC135.
- Con TAB y F1-F5 apretadas al empezar, se empieza con LEVEL 10-50.
- Una máquina MSX1 se queda colgada en p00:46DD esperando al VDP: hace falta
  MSX2.

## Código compartido con otros cartuchos de Konami

Este desensamblado se ha comparado, instrucción por instrucción, con
todos los demás de Konami de la serie. Cuenta un bloque cuando las
mismas instrucciones, al menos seis desde una etiqueta hasta su `ret`
o su salto sin condición, están en los dos cartuchos; las direcciones
no se miran, porque cambian de un cartucho a otro. De los otros 57,
**40** tienen al menos un bloque en común con este; estos son los
que más comparten:

| Cartucho | Bloques | Instrucciones | Por ejemplo (aquí = allí) |
|---|---:|---:|---|
| [Vampire Killer](https://antxiko.github.io/VampireKiller-disassembly/es/) | 68 | 1.003 | `lmmm` (p00:481B) = `copia_con_operacion` |
| [Ganbare Goemon! Karakuri Dōchū](https://antxiko.github.io/GanbareGoemon-disassembly/es/) | 65 | 970 | `lmmm` (p00:481B) |
| [Metal Gear](https://antxiko.github.io/MetalGear-disassembly/es/) | 54 | 853 | `lmmm` (p00:481B) = `copia_logica` |
| [The Treasure of Usas](https://antxiko.github.io/TreasureOfUsas-disassembly/es/) | 52 | 752 | `lmmm` (p00:481B) = `copia_con_operacion` |
| [Hinotori](https://antxiko.github.io/Hinotori-disassembly/es/) | 43 | 678 | `lmmm` (p00:481B) |
| [The Pro Yakyuu Gekitotsu Pennant Race](https://antxiko.github.io/PennantRace-disassembly/es/) | 30 | 460 | `lmmm` (p00:481B) = `copia_logica` |
| [Konami’s Game Master 2](https://antxiko.github.io/GameMaster2-disassembly/es/) | 26 | 429 | `lmmm` (p00:481B) = `vdp_lmmm` |
| [Gekitotsu Pennant Race 2](https://antxiko.github.io/PennantRace2-disassembly/es/) | 21 | 282 | `hmmv` (p00:479B) = `borra_bloque_vram` |
| [Hai no Majutsushi - Mahjong 2](https://antxiko.github.io/Majutsushi-disassembly/es/) | 18 | 202 | `rle_con_destino` (p00:45E9) = `vuelca_lista_vram` |
| [The Maze of Galious](https://antxiko.github.io/MazeOfGalious-disassembly/es/) | 17 | 197 | `el_sonido_desde_cero` (p04:6000) = `sonido_a_cero` |

La matriz entera, los 58 cartuchos entre sí, está en
[Las rutinas](https://antxiko.github.io/MSX-disassembly-database/es/LAS-RUTINAS.html) de la base de datos de la
serie, con el método y el programa que la mide.
