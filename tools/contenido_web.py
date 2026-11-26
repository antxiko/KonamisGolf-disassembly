#!/usr/bin/env python3
"""EL CONTENIDO de la web de este juego: lo unico que es de este juego.

jekyll.py y make_web.py son la maquinaria y no llevan dentro el nombre de
ningun juego: lo leen de aqui.
"""

NOMBRE = "Konami's Golf"
EDITOR = 'Konami'
ANIO = 1985
REPOSITORIO = 'https://github.com/antxiko/KonamisGolf-disassembly'

CODIGO = 8665
DATOS = 7719
ESTILO = '\n:root{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;--linea:#23262e;\n  --rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n@media (prefers-color-scheme:light){:root{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;\n  --panel:#f7f6f2;--linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}}\n:root[data-theme="dark"]{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;\n  --linea:#23262e;--rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n:root[data-theme="light"]{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;--panel:#f7f6f2;\n  --linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}\n*{box-sizing:border-box}\nbody{margin:0;background:var(--fondo);color:var(--tinta);padding:0 1.25rem 6rem;\n  font:15px/1.7 ui-monospace,"SF Mono",Menlo,Consolas,monospace}\n.w{max-width:1120px;margin:0 auto}\n.n{max-width:68ch}\nh1,h2,h3,h4{font-weight:400;text-wrap:balance}\na{color:var(--cyan)}\nimg{image-rendering:pixelated;max-width:100%;height:auto;display:block}\nheader.top{display:flex;flex-direction:column;align-items:center;gap:1.5rem;\n  padding:4rem 0 2rem;text-align:center}\nheader.top img{width:min(100%,642px)}\n.claim{max-width:60ch;color:var(--suave);font-size:1.05rem}\n.claim b{color:var(--tinta);font-weight:400}\n.ficha{display:flex;flex-wrap:wrap;justify-content:center;gap:0 1.5rem;width:100%;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--suave);\n  border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);padding:.85rem 0}\n.ficha b{color:var(--rojo);font-weight:400}\nnav{display:flex;flex-wrap:wrap;gap:1.25rem;justify-content:center;padding:1.25rem 0;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase}\nnav a{color:var(--suave);text-decoration:none;border-bottom:1px solid transparent}\nnav a:hover,nav a:focus{color:var(--tinta);border-bottom-color:var(--rojo)}\nnav.docs{border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);\n  margin-bottom:1rem}\nsection{margin-top:4.5rem;scroll-margin-top:1rem}\nsection>h2{font-size:1rem;letter-spacing:.1em;text-transform:uppercase;\n  border-left:3px solid var(--rojo);padding-left:.9rem;margin:0 0 1.5rem}\n.cifras{display:grid;gap:1px;background:var(--linea);border:1px solid var(--linea);\n  grid-template-columns:repeat(auto-fit,minmax(160px,1fr))}\n.cifra{background:var(--panel);padding:1.1rem}\n.cifra b{display:block;font-size:1.7rem;color:var(--oro);font-weight:400;\n  font-variant-numeric:tabular-nums;line-height:1.2}\n.cifra span{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--suave)}\n.hall{border-top:1px solid var(--linea);padding-top:1.75rem;margin-top:2.5rem}\n.hall:first-of-type{border-top:0;padding-top:0;margin-top:0}\n.hall h3{margin:0 0 .75rem;font-size:1.15rem;color:var(--rojo)}\n.hall h4{color:var(--oro);margin:1.5rem 0 .5rem;font-size:.95rem}\n.hall p{margin:0 0 1rem}\npre.asm{background:var(--panel);border-left:2px solid var(--verde);margin:1.25rem 0;\n  padding:1rem 1.1rem;overflow-x:auto;font-size:13px;line-height:1.6;color:var(--tinta)}\n.par{display:grid;gap:1.25rem;grid-template-columns:1fr}\n@media(min-width:820px){.par{grid-template-columns:1fr 1fr}}\n.par figure{margin:0}\ntable{border-collapse:collapse;width:100%;margin:1.25rem 0;font-size:13px;display:block;\n  overflow-x:auto}\nth,td{text-align:left;padding:.5rem .75rem;border-bottom:1px solid var(--linea)}\nth{color:var(--suave);font-weight:400;font-size:11px;letter-spacing:.07em;text-transform:uppercase}\ntd.num{font-variant-numeric:tabular-nums;color:var(--oro)}\n.nivel{margin-top:2rem}\n.nivel h3{margin:0 0 .9rem;font-size:.95rem;letter-spacing:.06em;text-transform:uppercase}\n.nivel em{color:var(--cyan);font-style:normal}\n.sep{color:var(--suave);margin:0 .6rem}\n.rejilla{display:grid;gap:.9rem;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}\n.rejilla figure{margin:0;background:var(--panel);box-shadow:0 0 0 1px var(--linea)}\n.rejilla figcaption{display:flex;justify-content:space-between;padding:.45rem .65rem;\n  font-size:11px;color:var(--suave);border-top:1px solid var(--linea)}\n.dir{font-variant-numeric:tabular-nums;color:var(--verde)}\nfooter{margin-top:5rem;padding-top:1.5rem;border-top:1px solid var(--linea);\n  color:var(--suave);font-size:12px}\n\n/* Aviso de trabajo en curso: tiene que verse antes que las cifras, porque un\n   100% mal leido hace mas dano que no ponerlo. */\n.aviso{background:#3a2a10;border-left:3px solid var(--oro);margin:1.5rem auto;\n  padding:1rem 1.2rem;max-width:900px;border-radius:4px}\n.aviso p{margin:0;color:var(--tinta);font-size:15px;line-height:1.65}\n.galeria{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));\n  gap:1.5rem;margin:1.5rem 0}\n.galeria figure{margin:0}\n.galeria img{width:100%;height:auto;image-rendering:pixelated;\n  border:1px solid var(--linea);border-radius:3px}\n.galeria figcaption{color:var(--suave);font-size:13px;margin-top:.5rem}\naudio{display:block;width:100%;max-width:640px;margin:.75rem 0 1.5rem}\n'
HOYOS = 9
METROS = 3512
PAR = 36
RUTINAS = 558

PIE_LEGAL = {'es': "<em>Konami's Golf</em> lo publico Konami para MSX; su numero de catalogo es RC-723 y son 16 KB. Todos los derechos sobre el juego siguen siendo de sus titulares. Este trabajo es de preservacion, estudio y documentacion, y la imagen del cartucho no se distribuye.", 'en': "<em>Konami's Golf</em> was published by Konami for the MSX; its catalogue number is RC-723 and it is 16 KB. All rights in the game remain with their holders. This is preservation, study and documentation work, and the cartridge image is not distributed."}

PORTADA = {
    'es': dict(
        titulo="Konami's Golf — desensamblado comentado",
        claim='Un campo de nueve hoyos en 16 KB, donde cada hoyo se guarda una sola vez y se lee de dos maneras, los gráficos valen el doble porque el cartucho los espeja al vuelo, y el viento se sortea con el registro de refresco de la memoria.',
        ficha=['Konami · <b>© Konami 1985</b>', 'Cartucho <b>RC-723</b>, 16 KB', 'MSX1 · <b>página 1</b>', 'Volcado <b>6c539f0a…</b>'],
        h_num='El cartucho en cifras',
        cifras=[('100 %', 'del binario explicado'), ('558', 'rutinas identificadas'), ('9', 'hoyos, par 36, 3.512 m'), ('8.665', 'bytes de código'), ('7.719', 'bytes de datos'), ('0', 'bytes sin identificar')],
        pie_leg='Esto es trabajo de documentación y preservación: el código y los gráficos siguen siendo de sus autores y de Konami, y la imagen del cartucho no se distribuye.',
        aviso='<b>Aquí no hay ninguna ilustración ni captura.</b> El rótulo, el golfista y <b>los nueve campos</b> están <b>dibujados desde los bytes de la ROM</b>, ejecutando en Python los mismos descompresores que corre el Z80, y comprobados byte a byte contra la VRAM del emulador: <b>cero diferencias en 385.199 bytes</b>, repartidos en 30 volcados. El listado y las cifras salen del binario y se reproducen con <code>make</code>.',
    ),
    'en': dict(
        titulo="Konami's Golf — a commented disassembly",
        claim='A nine-hole course in 16 KB, where every hole is stored once and read two ways, the graphics are worth double because the cartridge mirrors them on the fly, and the wind is drawn from the memory refresh register.',
        ficha=['Konami · <b>© Konami 1985</b>', 'An <b>RC-723</b> 16 KB cartridge', 'MSX1 · <b>page 1</b>', 'Dump <b>6c539f0a…</b>'],
        h_num='The cartridge in numbers',
        cifras=[('100%', 'of the binary explained'), ('558', 'routines identified'), ('9', 'holes, par 36, 3,512 m'), ('8,665', 'bytes of code'), ('7,719', 'bytes of data'), ('0', 'bytes unidentified')],
        pie_leg='This is documentation and preservation work: the code and artwork still belong to their authors and to Konami, and the cartridge image is not distributed.',
        aviso="<b>There is not one illustration or capture here.</b> The wordmark, the golfer and <b>all nine courses</b> are <b>drawn from the bytes of the ROM</b>, by running in Python the same decompressors the Z80 runs, and checked byte for byte against the emulator's VRAM: <b>zero differences across 385,199 bytes</b>, spread over 30 dumps. The listing and the numbers come from the binary and are reproducible with <code>make</code>.",
    ),
}

PAGINAS = [
    [('THE-GAME.html', 'EL-JUEGO.html', 'The game', 'El juego',
      'what the game is and how it plays',
      'qu&eacute; es el juego y c&oacute;mo se juega'),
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
      'empezar, el cartucho, el c&oacute;digo y el emulador')],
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

LOGOTIPO = 'rotulo.png'

# Los pies de las imagenes de la galeria: (imagen, pie en castellano, pie en ingles)
GALERIA = [('hoyos.png',
  '<b>Los nueve hoyos del campo</b>, cada uno con su panel: número, par, longitud en metros y la '
  'bandera puesta donde dice el cartucho. No son capturas: los pinta en Python el mismo intérprete '
  'de guiones del Z80, leyendo los punteros de 0x79BC. Que están bien no es una impresión — el '
  'plano se comparó celda a celda contra treinta volcados de openMSX, con <b>cero diferencias</b>',
  "<b>The course's nine holes</b>, each with its panel: number, par, length in metres and the flag "
  "placed where the cartridge says. These are not captures: Python paints them with the Z80's own "
  'script interpreter, following the pointers at 0x79BC. That they are right is not an impression '
  '— the plan was compared cell by cell against thirty openMSX dumps, with <b>zero '
  'differences</b>'),
 ('campo_1.png',
  'El hoyo 1 de cerca, par 4 y 475 metros. La columna de la izquierda es el panel entero tal como '
  'lo monta el cartucho; la casilla del viento va en blanco porque ese dato no está en la ROM, lo '
  'sortea el registro R',
  'Hole 1 up close, par 4 and 475 metres. The left column is the whole panel as the cartridge '
  'builds it; the wind cell is blank because that figure is not in the ROM — the R register draws '
  'it'),
 ('campo_5.png',
  'El hoyo 5, el único par 3 del campo: 168 metros, green casi pegado al tee y búnkeres por medio',
  "Hole 5, the course's only par 3: 168 metres, with the green almost on top of the tee and "
  'bunkers in between'),
 ('titulo.png',
  'La pantalla del título, montada con los pasos del propio cartucho: el guion de 0x44E9 '
  'descomprime los 38 tiles del rótulo y 0x4354 los coloca en dos filas de 19 desde la VRAM 0x3887',
  "The title screen, built with the cartridge's own steps: the script at 0x44E9 decompresses the "
  "wordmark's 38 tiles and 0x4354 lays them out in two rows of 19 from VRAM 0x3887"),
 ('bloques.png',
  'Los 54 códigos de casilla con los que se construye la vista en perspectiva, cada uno dibujado a '
  'las <b>cinco distancias</b> con que el cartucho los apila: el mismo código ocupa cuatro tiles '
  'de alto cerca y dos al fondo',
  'The 54 cell codes the perspective view is built from, each drawn at the <b>five distances</b> '
  'the cartridge stacks them at: the same code is four tiles tall up close and two at the back'),
 ('golfista.png',
  'Los siete cuadros del swing, descomprimidos desde 0x78FF y montados sprite a sprite como hace '
  '0x5862, con su orden de prioridad',
  "The swing's seven frames, decompressed from 0x78FF and assembled sprite by sprite the way "
  '0x5862 does it, in their priority order'),
 ('tiles.png',
  'Los 256 tiles del campo con su color, tal como quedan en la VRAM después de que 0x482E cargue '
  'los dibujos',
  "The course's 256 tiles with their colour, as they sit in VRAM once 0x482E has loaded the "
  'artwork'),
 ('sprites.png',
  'Los 32 patrones de sprite de 16×16 que hay cargados durante la partida: el golfista, la bola, '
  'su sombra y la bandera',
  'The 32 sprite patterns of 16×16 loaded during play: the golfer, the ball, its shadow and the '
  'flag'),
 ('fuente.png',
  'La fuente con la que se escribe todo. No es ASCII: E0 es la H, D3 la O, D9 la L y DC la E, y '
  'las cifras son 0xF0 más el dígito',
  'The font everything is written with. It is not ASCII: E0 is H, D3 is O, D9 is L and DC is E, '
  'and the digits are 0xF0 plus the digit')]
