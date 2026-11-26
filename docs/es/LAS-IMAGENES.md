# Lo que el cartucho dibuja

Debajo de cada imagen está de dónde sale y qué se está viendo.

![Los nueve hoyos del campo, cada uno con su panel: número, par, longitud en metros y la bandera puesta donde dice el cartucho. No son capturas: los pinta en Python el mismo intérprete de guiones del Z80, leyendo los punteros de 0x79BC. Que están bien no es una impresión — el plano se comparó celda a celda contra treinta volcados de openMSX, con cero diferencias](../imagenes/hoyos.png)

*<b>Los nueve hoyos del campo</b>, cada uno con su panel: número, par, longitud en metros y la bandera puesta donde dice el cartucho. No son capturas: los pinta en Python el mismo intérprete de guiones del Z80, leyendo los punteros de 0x79BC. Que están bien no es una impresión — el plano se comparó celda a celda contra treinta volcados de openMSX, con <b>cero diferencias</b>*

![El hoyo 1 de cerca, par 4 y 475 metros. La columna de la izquierda es el panel entero tal como lo monta el cartucho; la casilla del viento va en blanco porque ese dato no está en la ROM, lo sortea el registro R](../imagenes/campo_1.png)

*El hoyo 1 de cerca, par 4 y 475 metros. La columna de la izquierda es el panel entero tal como lo monta el cartucho; la casilla del viento va en blanco porque ese dato no está en la ROM, lo sortea el registro R*

![El hoyo 5, el único par 3 del campo: 168 metros, green casi pegado al tee y búnkeres por medio](../imagenes/campo_5.png)

*El hoyo 5, el único par 3 del campo: 168 metros, green casi pegado al tee y búnkeres por medio*

![La pantalla del título, montada con los pasos del propio cartucho: el guion de 0x44E9 descomprime los 38 tiles del rótulo y 0x4354 los coloca en dos filas de 19 desde la VRAM 0x3887](../imagenes/titulo.png)

*La pantalla del título, montada con los pasos del propio cartucho: el guion de 0x44E9 descomprime los 38 tiles del rótulo y 0x4354 los coloca en dos filas de 19 desde la VRAM 0x3887*

![Los 54 códigos de casilla con los que se construye la vista en perspectiva, cada uno dibujado a las cinco distancias con que el cartucho los apila: el mismo código ocupa cuatro tiles de alto cerca y dos al fondo](../imagenes/bloques.png)

*Los 54 códigos de casilla con los que se construye la vista en perspectiva, cada uno dibujado a las <b>cinco distancias</b> con que el cartucho los apila: el mismo código ocupa cuatro tiles de alto cerca y dos al fondo*

![Los siete cuadros del swing, descomprimidos desde 0x78FF y montados sprite a sprite como hace 0x5862, con su orden de prioridad](../imagenes/golfista.png)

*Los siete cuadros del swing, descomprimidos desde 0x78FF y montados sprite a sprite como hace 0x5862, con su orden de prioridad*

![Los 256 tiles del campo con su color, tal como quedan en la VRAM después de que 0x482E cargue los dibujos](../imagenes/tiles.png)

*Los 256 tiles del campo con su color, tal como quedan en la VRAM después de que 0x482E cargue los dibujos*

![Los 32 patrones de sprite de 16×16 que hay cargados durante la partida: el golfista, la bola, su sombra y la bandera](../imagenes/sprites.png)

*Los 32 patrones de sprite de 16×16 que hay cargados durante la partida: el golfista, la bola, su sombra y la bandera*

![La fuente con la que se escribe todo. No es ASCII: E0 es la H, D3 la O, D9 la L y DC la E, y las cifras son 0xF0 más el dígito](../imagenes/fuente.png)

*La fuente con la que se escribe todo. No es ASCII: E0 es la H, D3 la O, D9 la L y DC la E, y las cifras son 0xF0 más el dígito*
