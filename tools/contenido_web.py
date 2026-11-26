#!/usr/bin/env python3
"""EL CONTENIDO de la web de este cartucho: lo unico que es de este juego.

md2html.py y make_web.py son la maquinaria y no llevan dentro el nombre de
ningun juego: lo leen de aqui. Asi no se puede colar el texto de otro
cartucho al copiar la maquinaria.

Todas las cifras de aqui estan medidas sobre este cartucho, con las
herramientas de tools/: CODIGO y DATOS los imprime tools/presupuesto.py
(make sanity) y RUTINAS, INSTRUCCIONES y COMENTARIOS son la suma de los
bancos con codigo en tools/densidad.py (make densidad).
"""

NOMBRE = "King Kong 2: Yomigaeru Densetsu"
CATALOGO = "RC-745"
ANIO = 1986
REPOSITORIO = "https://github.com/antxiko/KingKong2-disassembly"

CODIGO = 37983
DATOS = 93089
RUTINAS = 2414
INSTRUCCIONES = 18093
COMENTARIOS = 7249


def densidad(idioma):
    """El porcentaje comentado, con la coma o el punto de cada idioma."""
    d = "%.1f" % (100.0 * COMENTARIOS / INSTRUCCIONES)
    return d.replace(".", ",") if idioma == "es" else d


PIE_LEGAL = {
    "es": "<em>King Kong 2: Yomigaeru Densetsu</em> (<em>King Kong 2: "
          "La leyenda renace</em>) lo public&oacute; Konami para MSX2 en 1986, "
          "con licencia de Shochiku-Fuji y De Laurentiis Entertainment Group; su "
          "n&uacute;mero de cat&aacute;logo es RC-745 y son 128 KB. Todos los "
          "derechos sobre el juego siguen siendo de sus titulares. Este trabajo "
          "es de preservaci&oacute;n, estudio y documentaci&oacute;n, y la imagen "
          "del cartucho no se distribuye.",
    "en": "<em>King Kong 2: Yomigaeru Densetsu</em> (<em>King Kong 2: The "
          "Legend Revived</em>) was published by Konami for the MSX2 in 1986, "
          "under licence from Shochiku-Fuji and De Laurentiis Entertainment "
          "Group; its catalogue number is RC-745 and it is 128 KB. All rights "
          "in the game remain with their holders. This is preservation, study "
          "and documentation work, and the cartridge image is not distributed.",
}

PORTADA = {
    "es": dict(
        titulo="King Kong 2: Yomigaeru Densetsu - desensamblado comentado",
        claim="Una isla de 140 pantallas, tres finales que dependen de los "
              "d&iacute;as y de las veces que contin&uacute;as, y un hacha que "
              "solo sirve contra un enemigo. Todo dibujado desde la ROM.",
        ficha=["Konami - <b>(c) Konami 1986</b>",
               "Cartucho <b>RC-745</b>, MegaROM de 128 KB (Konami4)",
               "<b>MSX2</b>", "Volcado <b>9c42a0b4...</b>"],
        aviso="<b>Aqu&iacute; no hay ninguna captura.</b> Todas las "
              "im&aacute;genes est&aacute;n <b>dibujadas desde los bytes de la "
              "ROM</b> con las tablas del propio cartucho: el t&iacute;tulo, la "
              "isla y sus zonas con lo que esconde cada pantalla, Mitchel, los "
              "enemigos, los jefes y los objetos. Est&aacute;n <b>cotejadas "
              "contra openMSX</b> en una m&aacute;quina MSX2: los jefes, 0 bytes "
              "distintos en sus siete pantallas. El listado y las cifras se "
              "reproducen con <code>make</code>, y el reensamblado devuelve la "
              "ROM <b>byte a byte</b>.",
    ),
    "en": dict(
        titulo="King Kong 2: Yomigaeru Densetsu - a commented disassembly",
        claim="A 140-screen island, three endings that depend on the days and "
              "on how many times you continue, and an axe that only works "
              "against one enemy. All drawn from the ROM.",
        ficha=["Konami - <b>(c) Konami 1986</b>",
               "An <b>RC-745</b> cartridge, a 128 KB MegaROM (Konami4)",
               "<b>MSX2</b>", "Dump <b>9c42a0b4...</b>"],
        aviso="<b>Not one capture here.</b> Every picture is <b>drawn from "
              "the bytes of the ROM</b> with the cartridge's own tables: the "
              "title, the island and its areas with what every screen hides, "
              "Mitchel, the enemies, the bosses and the items. They are "
              "<b>checked against openMSX</b> on an MSX2 machine: the bosses, 0 "
              "bytes different in their seven screens. The listing and the "
              "numbers are reproducible with <code>make</code>, and reassembling "
              "gives back the ROM <b>byte for byte</b>.",
    ),
}


# La cabecera: el rotulo del titulo, dibujado desde la ROM (tools/titulo.py)
LOGOTIPO = "rotulo.png"
GALERIA = [
    ("titulo.png",
     "El t&iacute;tulo montado desde las letras de 1 bit de "
     "<code>p06:A2A1</code>-<code>A561</code> y los cr&eacute;ditos de "
     "<code>p06:BAE7</code>. Cotejado contra el volcado de openMSX.",
     "The title built from the 1-bit letters at <code>p06:A2A1</code>-"
     "<code>A561</code> and the credits at <code>p06:BAE7</code>. Checked "
     "against the openMSX dump."),
    ("mapa_marcado.png",
     "Las 140 pantallas, la isla y once zonas, colocadas por sus vecinas "
     "(<code>p09:B1C5</code>); el orden de las salidas est&aacute; "
     "comprobado sacando a Mitchel por los bordes. Encima, en amarillo, los "
     "pasadizos y las salidas especiales con su destino; en rojo, lo que se "
     "quita y su suceso; en verde, los objetos que aparecen solos; en azul, "
     "qui&eacute;n habla en cada pantalla.",
     "The 140 screens, the island and eleven areas, placed by their "
     "neighbours (<code>p09:B1C5</code>); the order of the exits is checked "
     "by walking Mitchel out through the edges. On top, in yellow, the "
     "passages and the special exits with where they lead; in red, what can "
     "be removed and its event; in green, the items that appear on their "
     "own; in blue, who talks on each screen."),
    ("mitchel.png",
     "Mitchel en sus 17 poses, fuera y dentro del agua: un RLE por pose "
     "(<code>p13:7D9B</code>) y dos sprites de 16 &times; 16 superpuestos.",
     "Mitchel in his 17 poses, out of and in the water: one RLE per pose "
     "(<code>p13:7D9B</code>) and two overlaid 16 &times; 16 sprites."),
    ("enemigos.png",
     "Los 55 tipos de enemigo con el nombre que les da el juego "
     "(<code>p15:BA76</code>), dibujados con sus patrones y sus colores.",
     "The 55 enemy types with the name the game gives them "
     "(<code>p15:BA76</code>), drawn with their patterns and colours."),
    ("jefes.png",
     "Los cinco jefes que se pintan con el VDP, con la boca abierta y "
     "cerrada donde la abren (<code>p00:4BD0</code>, figuras de p14).",
     "The five bosses painted by the VDP, with their mouth open and shut "
     "where they open it (<code>p00:4BD0</code>, figures in p14)."),
    ("objetos.png",
     "Los 38 dibujos de <code>p07:630A</code> con su nombre en la fuente "
     "del juego (<code>p15:A069</code>).",
     "The 38 drawings at <code>p07:630A</code> with their names in the "
     "game's font (<code>p15:A069</code>)."),
    ("konami.png",
     "El logotipo de Konami que se destapa al encender.",
     "The Konami logo that is uncovered at power-on."),
]
ESTILO = '\n:root{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;--linea:#23262e;\n  --rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n@media (prefers-color-scheme:light){:root{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;\n  --panel:#f7f6f2;--linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}}\n:root[data-theme="dark"]{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;\n  --linea:#23262e;--rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n:root[data-theme="light"]{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;--panel:#f7f6f2;\n  --linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}\n*{box-sizing:border-box}\nbody{margin:0;background:var(--fondo);color:var(--tinta);padding:0 1.25rem 6rem;\n  font:15px/1.7 ui-monospace,"SF Mono",Menlo,Consolas,monospace}\n.w{max-width:1120px;margin:0 auto}\n.n{max-width:68ch}\nh1,h2,h3,h4{font-weight:400;text-wrap:balance}\na{color:var(--cyan)}\nimg{image-rendering:pixelated;max-width:100%;height:auto;display:block}\nheader.top{display:flex;flex-direction:column;align-items:center;gap:1.5rem;\n  padding:4rem 0 2rem;text-align:center}\nheader.top img{width:min(100%,642px)}\n.claim{max-width:60ch;color:var(--suave);font-size:1.05rem}\n.claim b{color:var(--tinta);font-weight:400}\n.ficha{display:flex;flex-wrap:wrap;justify-content:center;gap:0 1.5rem;width:100%;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--suave);\n  border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);padding:.85rem 0}\n.ficha b{color:var(--rojo);font-weight:400}\nnav{display:flex;flex-wrap:wrap;gap:1.25rem;justify-content:center;padding:1.25rem 0;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase}\nnav a{color:var(--suave);text-decoration:none;border-bottom:1px solid transparent}\nnav a:hover,nav a:focus{color:var(--tinta);border-bottom-color:var(--rojo)}\nnav.docs{border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);\n  margin-bottom:1rem}\nsection{margin-top:4.5rem;scroll-margin-top:1rem}\nsection>h2{font-size:1rem;letter-spacing:.1em;text-transform:uppercase;\n  border-left:3px solid var(--rojo);padding-left:.9rem;margin:0 0 1.5rem}\n.cifras{display:grid;gap:1px;background:var(--linea);border:1px solid var(--linea);\n  grid-template-columns:repeat(auto-fit,minmax(160px,1fr))}\n.cifra{background:var(--panel);padding:1.1rem}\n.cifra b{display:block;font-size:1.7rem;color:var(--oro);font-weight:400;\n  font-variant-numeric:tabular-nums;line-height:1.2}\n.cifra span{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--suave)}\n.hall{border-top:1px solid var(--linea);padding-top:1.75rem;margin-top:2.5rem}\n.hall:first-of-type{border-top:0;padding-top:0;margin-top:0}\n.hall h3{margin:0 0 .75rem;font-size:1.15rem;color:var(--rojo)}\n.hall h4{color:var(--oro);margin:1.5rem 0 .5rem;font-size:.95rem}\n.hall p{margin:0 0 1rem}\npre.asm{background:var(--panel);border-left:2px solid var(--verde);margin:1.25rem 0;\n  padding:1rem 1.1rem;overflow-x:auto;font-size:13px;line-height:1.6;color:var(--tinta)}\n.par{display:grid;gap:1.25rem;grid-template-columns:1fr}\n@media(min-width:820px){.par{grid-template-columns:1fr 1fr}}\n.par figure{margin:0}\ntable{border-collapse:collapse;width:100%;margin:1.25rem 0;font-size:13px;display:block;\n  overflow-x:auto}\nth,td{text-align:left;padding:.5rem .75rem;border-bottom:1px solid var(--linea)}\nth{color:var(--suave);font-weight:400;font-size:11px;letter-spacing:.07em;text-transform:uppercase}\ntd.num{font-variant-numeric:tabular-nums;color:var(--oro)}\n.nivel{margin-top:2rem}\n.nivel h3{margin:0 0 .9rem;font-size:.95rem;letter-spacing:.06em;text-transform:uppercase}\n.nivel em{color:var(--cyan);font-style:normal}\n.sep{color:var(--suave);margin:0 .6rem}\n.rejilla{display:grid;gap:.9rem;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}\n.rejilla figure{margin:0;background:var(--panel);box-shadow:0 0 0 1px var(--linea)}\n.rejilla figcaption{display:flex;justify-content:space-between;padding:.45rem .65rem;\n  font-size:11px;color:var(--suave);border-top:1px solid var(--linea)}\n.dir{font-variant-numeric:tabular-nums;color:var(--verde)}\nfooter{margin-top:5rem;padding-top:1.5rem;border-top:1px solid var(--linea);\n  color:var(--suave);font-size:12px}\n\n/* Aviso de trabajo en curso: tiene que verse antes que las cifras, porque un\n   100% mal leido hace mas dano que no ponerlo. */\n.aviso{background:#3a2a10;border-left:3px solid var(--oro);margin:1.5rem auto;\n  padding:1rem 1.2rem;max-width:900px;border-radius:4px}\n.aviso p{margin:0;color:var(--tinta);font-size:15px;line-height:1.65}\n.galeria{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));\n  gap:1.5rem;margin:1.5rem 0}\n.galeria figure{margin:0}\n.galeria img{width:100%;height:auto;image-rendering:pixelated;\n  border:1px solid var(--linea);border-radius:3px}\n.galeria figcaption{color:var(--suave);font-size:13px;margin-top:.5rem}\naudio{display:block;width:100%;max-width:640px;margin:.75rem 0 1.5rem}\n'

EDITOR = 'Konami'

# La portada: las cifras y el pie tal como estaban
for _i, _c in {'es': ([('100 %', 'del binario explicado'), ('2.414', 'rutinas con nombre'), ('40,1 %', 'del listado comentado'), ('37.983', 'bytes de código'), ('93.089', 'bytes de datos'), ('0', 'bytes sin identificar')], 'El cartucho en cifras', 'Esto es trabajo de documentación y preservación: el código y los gráficos siguen siendo de sus autores y de Konami, y la imagen del cartucho no se distribuye.'), 'en': ([('100%', 'of the binary explained'), ('2,414', 'named routines'), ('40.1%', 'of the listing commented'), ('37,983', 'bytes of code'), ('93,089', 'bytes of data'), ('0', 'bytes unidentified')], 'The cartridge in numbers', 'This is documentation and preservation work: the code and artwork still belong to their authors and to Konami, and the cartridge image is not distributed.')}.items():
    PORTADA[_i]["cifras"] = _c[0]
    PORTADA[_i]["h_num"] = _c[1]
    PORTADA[_i]["pie_leg"] = _c[2]

PAGINAS = [
    [('THE-GAME.html', 'EL-JUEGO.html', 'The game', 'El juego',
      'what the game is and how it plays',
      'qu&eacute; es el juego y c&oacute;mo se juega'),
     ('THE-TEXTS.html', 'LOS-TEXTOS.html', 'The texts', 'Los textos',
      'king Kong 2: Yomigaeru Densetsu only came out in Japanese',
      'king Kong 2: Yomigaeru Densetsu sali&#243; solo en japon&#233;s'),
     ('THE-PICTURES.html', 'LAS-IMAGENES.html', 'What the cartridge draws', 'Lo que el cartucho dibuja',
      'every picture drawn from the ROM, with its caption',
      'todas las im&aacute;genes dibujadas desde la ROM, con su pie'),
     ('THE-MUSIC.html', 'LA-MUSICA.html', 'The music', 'La m&#250;sica',
      'the tunes, from its own sound engine',
      'las m&uacute;sicas, de su propio motor de sonido')],
    [('CURIOSITIES.html', 'CURIOSIDADES.html', 'Curiosities', 'Curiosidades',
      'what turned up when taking it apart, and what is still open',
      'lo que apareci&oacute; al desmontarlo y lo que queda abierto')],
    [('UNDER-THE-HOOD.html', 'POR-DENTRO.html', 'Under the hood', 'Por dentro',
      'getting started, the cartridge, the code and the emulator',
      'empezar, el cartucho, el c&oacute;digo y el emulador'),
     ('THE-PATCH.html', 'EL-PARCHE.html', 'The patch', 'El parche',
      'a one-byte fix for the King Kong 2 translation by Imanok, Manuel Pazos and Ramones (KING KONG 2 ULTIMATE TRANSLATION,',
      'un arreglo de un byte para la traducci&#243;n de King Kong 2 de Imanok, Manuel Pazos y Ramones (KING KONG 2 ULTIMATE')],
]

VIEJAS = {
    'FINDINGS.html': 'CURIOSITIES.html',
    'HALLAZGOS.html': 'CURIOSIDADES.html',
    'GETTING-STARTED.html': 'UNDER-THE-HOOD.html',
    'EMPEZAR.html': 'POR-DENTRO.html',
    'IN-THE-EMULATOR.html': 'UNDER-THE-HOOD.html',
    'EN-EL-EMULADOR.html': 'POR-DENTRO.html',
    'OPEN-QUESTIONS.html': 'CURIOSITIES.html',
    'PREGUNTAS-ABIERTAS.html': 'CURIOSIDADES.html',
    'THE-CARTRIDGE.html': 'UNDER-THE-HOOD.html',
    'EL-CARTUCHO.html': 'POR-DENTRO.html',
    'THE-CODE.html': 'UNDER-THE-HOOD.html',
    'EL-CODIGO.html': 'POR-DENTRO.html',
}
