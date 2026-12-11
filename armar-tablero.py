"""Arma guiones.js del tablero de Betii Villanueva con el molde de los tableros de Sergio Rosa y Solmi.

    py armar-tablero.py

Formatos: reels de OTRAS cuentas del nicho que se salieron de su normal (medidos el 2026-12-11 en Instagram,
vistas contra la mediana de cada cuenta). Nada de hablar a cámara de corrido: Emanuel descartó el «yapping».
Las palabras de Betii salen de sus reels (lo que está entre «» lo dijo ella), pero sus videos NO son referencia.
Códigos de quién habla: V Betii · T la que pregunta · E pregunta en off · P en pantalla · B imagen · O voz en off.
Nada de cifras ni promesas de curación; «A validar» = lo confirma Betii.
"""
import json

F = {  # formato: (mecánica, reel de referencia, de quién y cuánto rindió, cómo se graba)
 'pregunta': ('una mujer le pregunta y ella le contesta', 'Dgu699ax-5P',
              '«¿Me voy a reencontrar con mi mamá?» · @vale.medium, 165 mil vistas (su normal: unas 7 mil)',
              'Dos sillas, de costado, luz de día. Una amiga o una consultante que acepte salir pregunta con sus palabras y Betii le contesta a ella, no a la cámara. Arranca con la pantalla partida: arriba la que pregunta, abajo Betii escuchando, y la pregunta en un cartel blanco.'),
 'pregunta2': ('una mujer le pregunta y ella le contesta', 'DgVH_P9h-w2',
               '«Mi papá se murió de golpe. ¿Lo vivió distinto?» · @vale.medium, 50 mil vistas (7 veces su normal)',
               'Igual que la anterior: dos personas sentadas, la pregunta en cartel blanco arriba, Betii le habla a la que preguntó. Se graba con dos celulares o con uno y se repite la toma de cada una.'),
 'caso': ('un caso contado con imágenes', 'DK29IiJCRnb',
          '«Hola, mirá, Cande…» · @vale.medium, 1 millón de vistas (142 veces su normal)',
          'Arranca con una imagen sola (una vela, una taza, unas manos) y su voz contando un caso sin nombres. Casi todo son imágenes de cosas reales; la cara aparece poco y al final.'),
 'reiki': ('recibí este reiki', 'Dfx12LjBbYD',
           '«Por favor aceptá este reiki para…» · @funsanarte, 77 mil vistas (56 veces su normal)',
           'Plano medio de frente, fondo de su casa. Ella no habla: mueve las manos hacia la cámara, despacio, con música suave. Arriba, un texto que dice para qué es.'),
 'conmigo': ('hacelo conmigo', 'DenBgoehc-F',
             '«Rezá conmigo y así curamos…» · @lacasadelcurandero, 359 mil vistas (10 veces su normal)',
             'Ella guía y quien mira lo hace en el momento. Frases cortas con pausas de verdad y el texto en pantalla de lo que hay que hacer. No explica: acompaña.'),
 'movimiento': ('un movimiento y una frase', 'DgNK3t5xFRZ',
                '«Tu cuello no está duro, está cansado de sostener» · @matutayogui, 148 mil vistas (14 veces su normal)',
                'Ella hace un movimiento simple (soltar los hombros, estirar, respirar) sin hablar. La frase va fija en pantalla todo el video. Celular apoyado, una sola toma.'),
 'texto': ('texto largo sobre un movimiento', 'DaLgB2gxCQn',
           '«2027 está a solo 6 meses…» · @matutayogui, 184 mil vistas (17 veces su normal)',
           'Ella estirando o corriendo, en una sola toma corta que se repite. Arriba, un texto de varias líneas para leer: el video dura menos que la lectura y se vuelve a ver.'),
 'espacio': ('así es el lugar y una sesión', 'DMLM7TRsHfX',
             'Recorrido por el centro · @espaciosagradoholistico, 18 mil vistas (17 veces su normal)',
             'Tomas cortas, de dos o tres segundos: la puerta, la camilla, el mate, las manos. Voz en off corta y texto en mayúsculas. Si aparece alguien en sesión, con permiso o actuado.'),
 'escrita': ('una historia escrita en carteles', 'Da0XsuOR75G',
             '«Los secretos del sistema muchas veces tardan…» · @sanandomiarbol, 62 mil vistas (8 veces su normal)',
             'Sin voz. La historia va en carteles blancos arriba y abajo imágenes reales: fotos viejas de familia (con permiso), una mesa puesta, unas manos. Música baja.'),
}
L = lambda t, q, x, n='': [t, q, x, n]
AV = 'A validar'
PAZ = 'Si algo de esto te resuena, escribime PAZ y te cuento cómo trabajo.'
CIERRES = [PAZ, 'Si te resuena, comentá PAZ y te escribo.', 'Si querés mirarlo conmigo, escribime PAZ. Te espero.']


def ver(v, f, titulo, lineas, cierre, hooks, cierres=None, meta='Duración ≈30 s'):
    mec, ej, ejde, nota = F[f]
    return {'v': v, 'f': f, 'titulo': titulo, 'mecanica': mec, 'meta': meta, 'ej': ej, 'ejde': ejde, 'nota': nota,
            'lineas': lineas, 'cierre': cierre, 'hooks': hooks, 'cierres': cierres or CIERRES, 'hookIdx': 0}


def tema(r, tema_txt, para, rec, porque, versiones):
    a, *otras = versiones
    return {'r': r, 'tipo': F[a['f']][0][0].upper() + F[a['f']][0][1:] + ' · ' + para + ' · PAZ', 'titulo': tema_txt,
            'meta': a['meta'] + ' · ' + para + ' · cierra en PAZ', 'ej': a['ej'], 'ejde': a['ejde'], 'nota': a['nota'],
            'lineas': a['lineas'], 'cierre': a['cierre'], 'hooks': a['hooks'], 'cierres': a['cierres'], 'hookIdx': 0,
            'recomendacion': 'grabar ' + rec + ' — ' + porque,
            'versiones': [{k: x[k] for k in x if k != 'f'} for x in otras]}


T = []

# ── B-01 · Presentación ───────────────────────────────────────────────────────────────────────────
T.append(tema('B-01', 'Presentación: la que se ocupaba de todos', 'para fijar', 'A',
  'la pregunta de otra mujer es lo que más rinde en el nicho (@vale.medium) y le saca el monólogo a la presentación.', [
  ver('A', 'pregunta', '«¿Por qué empezaste con esto?»', [
    L('0:00', 'T', '¿Y vos por qué empezaste con esto?', 'Pantalla partida · cartel blanco: ¿POR QUÉ EMPEZASTE CON ESTO?'),
    L('0:03', 'V', 'Porque durante muchos años fui la mujer que se ocupaba de todos y de todo.', 'Le contesta a ella, no a la cámara'),
    L('0:08', 'V', 'Mis hijas, mi casa, el aula. Y no había lugar para mí.'),
    L('0:13', 'T', '¿Y cuándo te diste cuenta?'),
    L('0:15', 'V', 'Cuando entendí que vivía en un lugar de supervivencia. Le decía a todos que estaba bien.'),
    L('0:21', 'V', 'Hice mucho trabajo personal. Así llegué a la biodescodificación y al reiki. Aprendí a elegirme.'),
    L('0:28', 'V', 'Hoy acompaño a mujeres que están donde yo estuve. En San Pedro y online.', 'En pantalla: BETII · SAN PEDRO Y ONLINE')],
    PAZ,
    ['¿Y vos por qué empezaste con esto?', '¿Siempre fuiste así de tranquila?', '¿Cómo llega una docente a la biodescodificación?',
     '¿Qué hacías antes de esto?'],
    meta='Duración ≈35 s'),
  ver('B', 'texto', 'Corriendo, con su historia escrita', [
    L('0:00', 'B', 'Ella corriendo por la costanera, una sola toma de ocho segundos que se repite.'),
    L('0:00', 'P', 'Durante muchos años fui la mujer que se ocupaba de todos y de todo.', 'Texto fijo arriba, en varias líneas'),
    L('0:00', 'P', 'Mis hijas. Mi casa. El aula. Todos.'),
    L('0:00', 'P', 'Y no había lugar para mí.'),
    L('0:00', 'P', 'Un día entendí que no estaba viviendo: estaba sobreviviendo.'),
    L('0:00', 'P', 'Hoy acompaño a mujeres a mirarse y a elegirse. Biodescodificación y reiki, en San Pedro y online.'),
    L('0:00', 'P', 'Soy Betii.')],
    PAZ,
    ['Durante muchos años fui la mujer que se ocupaba de todos y de todo.', 'No había lugar para mí. Y tardé años en darme cuenta.',
     'Corría para llegar entera a la noche.'],
    meta='Duración ≈8 s en loop'),
  ver('C', 'espacio', 'Así es donde atiendo', [
    L('0:00', 'B', 'La puerta que se abre. Texto: BIODESCODIFICACIÓN Y REIKI EN SAN PEDRO'),
    L('0:02', 'O', 'Este es el lugar donde las mujeres vienen a mirarse.'),
    L('0:05', 'B', 'El mate, dos tazas, la silla de enfrente.'),
    L('0:07', 'O', 'Yo no vengo a decirte qué es lo que te pasa. Te pregunto, y vos te escuchás.'),
    L('0:13', 'B', 'Sus manos sobre la camilla. Texto: REIKI'),
    L('0:15', 'O', 'Soy Betii. Docente, mamá de tres hijas, y durante años la que se ocupaba de todos.'),
    L('0:21', 'B', 'Ella sentada, mira a cámara y sonríe.'),
    L('0:23', 'O', 'Acá también hay lugar para vos. Presencial u online.')],
    PAZ,
    ['Este es el lugar donde las mujeres vienen a mirarse.', 'Así es donde atiendo en San Pedro.',
     'Acá nadie te dice qué te pasa.'],
    meta='Duración ≈28 s'),
]))

# ── B-02 · Cómo es una sesión ──────────────────────────────────────────────────────────────────────
T.append(tema('B-02', '«Nunca hice. ¿Cómo es?»', 'para que se animen', 'A',
  'es la duda que más frena a quien nunca hizo, y en boca de otra mujer suena a la de quien mira.', [
  ver('A', 'pregunta2', '«Nunca hice. ¿Qué pasa en una sesión?»', [
    L('0:00', 'T', 'Nunca hice biodescodificación y me da un poco de miedo. ¿Qué pasa en una sesión?', 'Cartel blanco arriba: NUNCA HICE. ¿QUÉ PASA EN UNA SESIÓN?'),
    L('0:04', 'V', 'Esto me lo preguntan mucho. Quedate tranquila: no vengo a decirte qué es lo que te pasa.'),
    L('0:08', 'V', 'Te pregunto. ¿Qué te está pasando? ¿Desde cuándo? ¿Qué sentiste?'),
    L('0:14', 'T', '¿Y si no sé qué decir?'),
    L('0:16', 'V', 'Está bien. Lo que tiene que aparecer, aparece. Vos ya lo traés.'),
    L('0:21', 'V', 'Yo te acompaño a escucharte. Y lo que encontramos, lo mirás vos.'),
    L('0:26', 'T', 'Asiente. Las dos se ríen.')],
    PAZ,
    ['Nunca hice biodescodificación. ¿Qué pasa en una sesión?', '¿Tengo que contarte toda mi vida?',
     '¿Y si no sé qué decir?', '¿Vos me vas a decir qué me pasa?'],
    meta='Duración ≈30 s'),
  ver('B', 'espacio', 'Una sesión, de la puerta a la despedida', [
    L('0:00', 'B', 'Timbre. La puerta. Texto: ASÍ ES UNA SESIÓN'),
    L('0:02', 'O', 'Llegás. Hay mate, o té si preferís.'),
    L('0:05', 'B', 'Dos tazas sobre la mesa.'),
    L('0:06', 'O', 'Te pregunto qué te trae. No te digo qué te pasa: te pregunto.'),
    L('0:11', 'B', 'Sus manos, una hoja, una lapicera.'),
    L('0:13', 'O', 'Lo que aparece, lo miramos juntas. Si querés, cerramos con reiki.'),
    L('0:18', 'B', 'Las manos sobre la camilla.'),
    L('0:20', 'O', 'Y te vas con algo tuyo para mirar en casa.'),
    L('0:23', 'B', 'La puerta que se cierra.')],
    PAZ,
    ['Así es una sesión, de la puerta a la despedida.', 'Si nunca hiciste, mirá esto antes de escribirme.',
     'No es lo que te imaginás.'],
    meta='Duración ≈25 s'),
  ver('C', 'caso', 'La que vino sin saber qué decir', [
    L('0:00', 'T', 'Betii, ¿y si voy y no sé qué decir?', 'Alguien le pregunta; arranca como en el de @vale.medium'),
    L('0:02', 'V', 'Dejame que te cuente lo de una mujer que vino hace poco. Le cambio el nombre.', 'Caso real, sin datos que la identifiquen. ' + AV),
    L('0:05', 'B', 'Una taza humeando sobre la mesa. Desde acá, casi todo son imágenes y su voz.'),
    L('0:05', 'O', 'Se sentó y me dijo: «No sé qué te voy a contar».'),
    L('0:08', 'B', 'Sus manos alrededor de la taza.'),
    L('0:09', 'O', 'Le pregunté qué necesitaba ese día. Se quedó callada un rato largo.'),
    L('0:14', 'O', 'Y después habló cuarenta minutos.', 'Sin número si no lo recuerda exacto. ' + AV),
    L('0:17', 'O', 'Cuando se iba me dijo: «Vine a contarte nada y te conté lo que no le dije a nadie».', 'El giro. Solo si pasó. ' + AV),
    L('0:21', 'B', 'Betii, de frente, sonríe.'),
    L('0:22', 'V', 'Lo que tiene que aparecer, aparece. Vos ya lo traés.')],
    PAZ,
    ['Hace poco vino una mujer que nunca había hecho nada de esto.', '«No sé qué te voy a contar», me dijo.',
     'Llegó diciendo que no tenía nada para decir.'],
    meta='Duración ≈25 s'),
]))

# ── B-03 · «Dejá, yo lo hago» ──────────────────────────────────────────────────────────────────────
T.append(tema('B-03', '«Dejá, yo lo hago»', 'para traer gente nueva', 'A',
  'movimiento y frase es lo que más se comparte en el rubro; se entiende sin sonido y no hace falta hablar.', [
  ver('A', 'movimiento', 'Los hombros que sostienen a todos', [
    L('0:00', 'B', 'Ella de espaldas, sube los hombros hasta las orejas y los suelta despacio. Una sola toma.'),
    L('0:00', 'P', 'No estás cansada de hacer. Estás cansada de hacerlo sola.', 'Frase fija en pantalla todo el video'),
    L('0:06', 'P', 'Soltá los hombros. Ahora.', 'Segunda línea, más chica, desde el segundo 6')],
    'Si sos la que se ocupa de todos y de todo, escribime PAZ.',
    ['No estás cansada de hacer. Estás cansada de hacerlo sola.', 'Tus hombros no son para sostener a todos.',
     '«Dejá, yo lo hago.» ¿Cuántas veces hoy?'],
    meta='Duración ≈12 s'),
  ver('B', 'pregunta', '«¿Por qué siempre termino haciendo todo yo?»', [
    L('0:00', 'T', 'En mi casa, en el trabajo, en todos lados: ¿por qué siempre termino haciendo todo yo?', 'Cartel blanco arriba: ¿POR QUÉ SIEMPRE TERMINO HACIENDO TODO YO?'),
    L('0:03', 'V', '¿Cuántas veces por día decís «dejá, yo lo hago»?'),
    L('0:06', 'T', 'Se ríe. Muchas.'),
    L('0:08', 'V', 'Desde mi mirada, ahí hay algo para mirar. A veces aprendiste que si no lo hacías vos, no te querían.'),
    L('0:15', 'V', 'Y hacerlo sola parece ser fuerte. A veces es no saber pedir.'),
    L('0:20', 'T', '¿Y qué hago?'),
    L('0:21', 'V', 'Esta semana, una sola vez, no lo digas. Dejá que lo haga otro, aunque lo haga distinto.')],
    PAZ,
    ['¿Por qué siempre termino haciendo todo yo?', '¿Está mal que no me guste pedir ayuda?', '¿Por qué me cuesta tanto delegar?'],
    meta='Duración ≈28 s'),
  ver('C', 'texto', 'Lavando los platos, con el texto arriba', [
    L('0:00', 'B', 'Ella lavando los platos de la cena de todos. Una toma de ocho segundos que se repite.'),
    L('0:00', 'P', '«Dejá, yo lo hago.»', 'Texto arriba, varias líneas'),
    L('0:00', 'P', 'Lo decís en la cena, en el trabajo, en el grupo de la escuela.'),
    L('0:00', 'P', 'Y a la noche estás agotada, y no sabés por qué.'),
    L('0:00', 'P', 'Hacerlo sola no es ser fuerte. A veces es no saber pedir.'),
    L('0:00', 'P', 'Esta semana, una vez, no lo digas.')],
    PAZ,
    ['«Dejá, yo lo hago.»', 'Lo decís en la cena, en el trabajo y en el grupo de la escuela.', '¿Quién lava los platos en tu casa?'],
    meta='Duración ≈8 s en loop'),
]))

# ── B-04 · Ejercicio ───────────────────────────────────────────────────────────────────────────────
T.append(tema('B-04', '¿Qué necesitabas en ese momento?', 'para que comenten', 'A',
  'el «hacelo conmigo» hace que la gente se quede hasta el final y comente lo que le salió.', [
  ver('A', 'conmigo', 'Hacelo conmigo: una pregunta', [
    L('0:00', 'V', 'Si hoy te enojaste o te angustiaste y no sabés por qué, hacelo conmigo. Cerrá los ojos.', 'En pantalla: HACELO CONMIGO'),
    L('0:04', 'V', 'Pensá en un momento de hoy en que te enojaste, o te angustiaste.'),
    L('0:09', 'B', 'Silencio de tres segundos. Ella con los ojos cerrados.'),
    L('0:12', 'V', 'Ahora preguntate: ¿qué necesitabas en ese momento?', 'En pantalla: ¿QUÉ NECESITABAS EN ESE MOMENTO?'),
    L('0:17', 'B', 'Silencio de tres segundos.'),
    L('0:20', 'V', 'Lo que aparece no te lo traigo yo. Ya lo traías vos.'),
    L('0:24', 'V', 'Miralo otra vez esta noche, antes de dormir. Y escribí en los comentarios una sola palabra: la que te salió.')],
    PAZ,
    ['Si hoy te enojaste y no sabés por qué, hacelo conmigo.', 'Hacelo conmigo. Cerrá los ojos un segundo.', 'Un minuto. Una pregunta. Y una palabra.', 'Esto que vas a hacer ahora lo hago en las sesiones.'],
    meta='Duración ≈30 s'),
  ver('B', 'movimiento', 'Respirar con una pregunta en pantalla', [
    L('0:00', 'B', 'Ella sentada, las manos en el pecho, respira lento tres veces. No habla.'),
    L('0:00', 'P', '¿Qué necesitabas en ese momento?', 'Frase fija en pantalla'),
    L('0:08', 'P', 'Respirá conmigo y contestate.', 'Segunda línea')],
    'Contame en una palabra qué te salió. Y si querés mirarlo conmigo, escribime PAZ.',
    ['¿Qué necesitabas en ese momento?', 'Respirá conmigo y contestate.', 'Antes de seguir scrolleando, respirá.'],
    meta='Duración ≈15 s'),
  ver('C', 'pregunta2', '«Me enojo por todo. ¿Qué hago?»', [
    L('0:00', 'T', 'Últimamente me enojo por todo. ¿Qué hago?', 'Cartel blanco arriba'),
    L('0:03', 'V', 'Pensá en la última vez. ¿Qué pasó?'),
    L('0:06', 'T', 'Mi hija no me contestó un mensaje.'),
    L('0:08', 'V', '¿Y qué necesitabas en ese momento?'),
    L('0:11', 'T', 'Se queda pensando. Que me tengan en cuenta.'),
    L('0:15', 'V', 'Ahí está. No era el mensaje. El enojo te estaba mostrando algo.'),
    L('0:20', 'V', 'Animate a escucharte. Con esa pregunta alcanza para empezar.')],
    PAZ,
    ['Últimamente me enojo por todo. ¿Qué hago?', '¿Por qué me enojo por cosas que no tienen importancia?', '¿Es normal enojarme con los que más quiero?'],
    meta='Duración ≈25 s'),
]))

# ── B-05 · Reiki ───────────────────────────────────────────────────────────────────────────────────
T.append(tema('B-05', 'Recibí este reiki', 'para gente nueva', 'A',
  'el reiki a cámara en silencio es el formato que más se disparó en el nicho (56 veces su normal) y es lo que ella hace.', [
  ver('A', 'reiki', 'Reiki para soltar el cansancio de sostener', [
    L('0:00', 'P', 'Si llegaste hasta acá, recibí este reiki para soltar el cansancio de sostener a todos.', 'Texto arriba, fijo'),
    L('0:00', 'B', 'Ella, de frente, cierra los ojos y lleva las manos hacia la cámara. Movimientos lentos, en silencio.'),
    L('0:15', 'B', 'Abre los ojos y apoya las manos en el pecho.'),
    L('0:18', 'P', 'Quedate respirando un momento.')],
    'Si sentiste algo, contámelo. Y si querés una sesión, escribime PAZ.',
    ['Si llegaste hasta acá, recibí este reiki.', 'Este reiki es para la que sostiene a todos.', 'Frená un minuto y recibí esto.'],
    meta='Duración ≈20 s'),
  ver('B', 'pregunta', '«¿Qué se siente en una sesión de reiki?»', [
    L('0:00', 'T', '¿Qué se siente en una sesión de reiki?', 'Cartel blanco arriba'),
    L('0:03', 'V', 'Cada una lo siente distinto. Hay quien siente calor en las manos, hay quien se duerme.'),
    L('0:09', 'T', '¿Y si no siento nada?'),
    L('0:11', 'V', 'Está bien también. No hay que hacer nada: solo recibir.'),
    L('0:15', 'V', 'Para muchas mujeres es la primera hora en mucho tiempo en que nadie les pide nada.', AV)],
    PAZ,
    ['¿Qué se siente en una sesión de reiki?', '¿Y si no siento nada?', '¿El reiki es para mí si nunca hice nada de esto?'],
    meta='Duración ≈22 s'),
  ver('C', 'espacio', 'Una hora en la que nadie te pide nada', [
    L('0:00', 'B', 'La camilla con la manta. Texto: UNA HORA EN LA QUE NADIE TE PIDE NADA'),
    L('0:03', 'B', 'Luz de ventana, una vela.'),
    L('0:05', 'O', 'Te acostás. No tenés que contar nada.'),
    L('0:08', 'B', 'Sus manos, sobre los hombros de alguien (con permiso).'),
    L('0:10', 'O', 'Solo recibís.'),
    L('0:12', 'B', 'Las manos se apoyan en el pecho.'),
    L('0:14', 'O', 'Reiki, en San Pedro.')],
    PAZ,
    ['Una hora en la que nadie te pide nada.', 'Te acostás. No tenés que contar nada.', '¿Cuándo fue la última vez que alguien te cuidó a vos?'],
    meta='Duración ≈17 s'),
]))

# ── B-06 · Lo que se hereda ────────────────────────────────────────────────────────────────────────
T.append(tema('B-06', 'Lo que viene de tu mamá y de tu abuela', 'para que la conozcan', 'A',
  'la historia que pasa de generación en generación es el tema de la biodescodificación que más rinde (@sanandomiarbol), y contada en carteles no necesita cara.', [
  ver('A', 'escrita', 'Tres mujeres que se ocupaban de todos', [
    L('0:00', 'P', 'Mi abuela se ocupaba de todos.', 'Cartel blanco arriba. Abajo: una foto vieja de familia (con permiso). ' + AV),
    L('0:03', 'P', 'Mi mamá se ocupaba de todos.', 'Abajo: una mesa puesta para muchos'),
    L('0:06', 'P', 'Yo me ocupaba de todos.', 'Abajo: sus manos sirviendo'),
    L('0:09', 'P', 'Nadie nos dijo que había otra forma.'),
    L('0:12', 'P', 'Lo que no se mira se repite.', 'Abajo: sus hijas, de espaldas, con permiso'),
    L('0:15', 'P', 'Yo elegí mirarlo. Para que la historia cambie conmigo.')],
    PAZ,
    ['Mi abuela se ocupaba de todos. Mi mamá también. Yo también.', 'Lo que no se mira se repite.', '¿De quién aprendiste a no pedir ayuda?'],
    meta='Duración ≈18 s'),
  ver('B', 'caso', 'La que repetía lo de su mamá', [
    L('0:00', 'T', '¿De verdad lo de la familia se repite?', 'Alguien le pregunta'),
    L('0:02', 'V', 'Dejame que te cuente lo de una mujer que vino a verme. Le cambio el nombre.', 'Caso real, sin datos que la identifiquen. ' + AV),
    L('0:05', 'B', 'Una foto vieja sobre la mesa.'),
    L('0:06', 'O', 'No entendía por qué vivía cansada.'),
    L('0:05', 'O', 'Le pregunté cómo era su mamá. «Hacía todo sola», me dijo. «Nunca se quejaba.»'),
    L('0:10', 'B', 'Unas manos que ordenan una mesa.'),
    L('0:11', 'O', 'Y ahí se escuchó. Estaba repitiendo la historia de su mamá.'),
    L('0:16', 'B', 'Betii, de frente.'),
    L('0:17', 'V', 'Desde mi mirada, lo que no se mira se repite. Mirarlo es el primer paso para elegir distinto.')],
    PAZ,
    ['Vino una mujer que no entendía por qué vivía cansada.', '«Hacía todo sola. Nunca se quejaba.»', '¿Te parecés a tu mamá en lo que no te gusta?'],
    meta='Duración ≈25 s'),
  ver('C', 'pregunta', '«¿Lo que le pasó a mi mamá me pasa a mí?»', [
    L('0:00', 'T', 'Mi mamá vivió para los demás y yo estoy igual. ¿Puede ser que lo esté repitiendo?', 'Cartel blanco arriba: ¿ESTOY REPITIENDO LO DE MI MAMÁ?'),
    L('0:04', 'V', '¿Qué es lo que ves que se repite?'),
    L('0:06', 'T', 'Que me ocupo de todos y nadie se ocupa de mí.'),
    L('0:09', 'V', 'Desde la biodescodificación, muchas veces cargamos con lo que no se resolvió antes.'),
    L('0:15', 'V', 'No es culpa de tu mamá ni tuya. Es algo para mirar.'),
    L('0:19', 'V', 'Cuando lo mirás, podés elegir distinto.')],
    PAZ,
    ['¿Puede ser que esté repitiendo lo que vivió mi mamá?', '¿Por qué me parezco a mi mamá en lo que no me gusta?', '¿Las heridas se heredan?'],
    meta='Duración ≈24 s'),
]))

# ── Ideas para lo que sigue: más formatos que se salieron de escala en el nicho ────────────────────
IDEAS = {'n': 7, 'titulo': 'Ideas para lo que sigue', 'resumen': 'Más formatos que funcionaron en el rubro. Si te gusta alguno, tocá «Lo haría»',
         'labels': ['Cómo es', 'Cómo lo harías vos', 'Qué pide'], 'items': [
  {'id': 'DgcolndB8T7', 'formato': 'Te cruzan: «¿Vos sos la que…?»', 'cuenta': '@vale.medium', 'datos': '315 mil vistas · 45 veces su normal',
   'tags': ['pregunta', 'afuera'],
   'mecanica': ['Arranca como un encuentro en la calle: «Ay, perdón, ¿vos sos la que…?».', 'La que la para cuenta algo suyo y pregunta; ella contesta corto, de pie, y cierra con una palabra para comentar.'],
   'ideas': ['«¿Vos sos la que hace biodescodificación? Mirá, yo hace meses que no duermo bien…»', '«¿Vos hacés reiki? ¿Y eso para qué sirve?»'],
   'pide': 'Una amiga que la pare en la calle y alguien que grabe.'},
  {'id': 'DfBX4MXtE5t', 'formato': 'La frase que alguien dijo en una sesión', 'cuenta': '@elcuerpohablapodcast', 'datos': '4,6 millones de vistas · 326 veces su normal',
   'tags': ['charla', 'frase fuerte'],
   'mecanica': ['Arranca con una frase fuerte que dijo una paciente, en cartel amarillo.', 'Charla entre dos personas sentadas; se entiende sin conocer a nadie.'],
   'ideas': ['«Me dijo: "Yo ya no sé qué me gusta"».', '«"Me siento mala madre por querer estar sola"».'],
   'pide': 'Alguien con quien charlar (otra terapeuta, una amiga) y frases sin datos de quién las dijo.'},
  {'id': 'DccdKcHtkUB', 'formato': 'El taller por dentro', 'cuenta': '@carolinapeisci', 'datos': '20,9 mil vistas · 5 veces su normal',
   'tags': ['taller', 'texto'],
   'mecanica': ['Tomas del lugar vacío y de la gente haciendo los ejercicios.', 'Carteles cortos: «Esto no es teoría», «Traé tu síntoma. Entendé su origen».'],
   'ideas': ['Si arma un encuentro en grupo en San Pedro, grabarlo así.'],
   'pide': 'Un encuentro o taller, y permiso de quienes salen.'},
  {'id': 'DaLgB2gxCQn', 'formato': 'Texto largo para leer, con algo de fondo', 'cuenta': '@matutayogui', 'datos': '184 mil vistas · 17 veces su normal',
   'tags': ['texto', 'sin hablar'],
   'mecanica': ['Un texto de varias líneas fijo arriba; abajo ella estirando en una toma corta.', 'Se vuelve a ver para terminar de leer.'],
   'ideas': ['Una carta a la mujer que fue hace diez años.', '«Cosas que dejé de hacer cuando empecé a elegirme» (sin enumerar).'],
   'pide': 'Nada: celular apoyado.'},
 ]}

POR_TEMA = {t['r']: t for t in T}
ORDEN = ['B-01', 'B-02', 'B-03', 'B-04', 'B-05', 'B-06']
PORQUE = {
  'B-01': 'Primera. Se fija arriba del perfil.',
  'B-02': 'Segunda. Quien llega por la presentación tiene al lado cómo es una sesión.',
  'B-03': 'Tercera. Se entiende sin sonido: la primera para gente que no la conoce.',
  'B-04': 'Cuarta. Para que la gente comente y le escriba.',
  'B-05': 'Quinta. Reiki, lo otro que hace, en el formato que más rinde.',
  'B-06': 'Sexta. Cierra el mes con lo propio de la biodescodificación.',
}

D = {
  'titulo': 'Los primeros seis, con formatos que funcionan.',
  'intro': [
    'Seis videos, uno por semana. Cada uno tiene tres formas de grabarlo: A, B y C. Elegí la que te salga más natural.',
    'Ninguno es hablar a cámara de corrido. Cada formato sale de un video de otra cuenta del rubro que tuvo muchas más vistas que lo normal de esa cuenta: lo tenés a la derecha de cada guion.',
    'Varios se graban con otra mujer que te pregunta (una amiga o una consultante que quiera salir). Es lo que más le funciona a @vale.medium.',
    'Las frases salen de lo que vos ya dijiste: «la mujer que se ocupaba de todos y de todo», «no había lugar para mí», «aprendí a elegirme», «no vengo a decirte qué es lo que te pasa», «¿qué necesitabas en ese momento?».',
    'Todos los textos se pueden cambiar: tocá cualquier frase y escribí encima. Se guarda solo. Abajo de cada guion hay otros arranques y cierres para elegir.',
    'Lo marcado «A validar» es algo que solo vos sabés. Ninguno promete curar nada ni lleva cifras.',
  ],
  'reglas': [
    'Un video por semana.',
    'Todos cierran igual: «escribime PAZ». Así sabemos qué video trajo cada mensaje.',
    'Nada de hablar a cámara de corrido: preguntas, imágenes, texto en pantalla o reiki en silencio.',
    'Siempre cosas tuyas y de verdad: tu casa, tu mate, tus manos. Nada de imágenes de banco ni hechas con IA.',
    'Cuando un video se graba, tocá «Marcar hecho» y pasa a la fila «Hechos».',
  ],
  'refs': [],
  'tanda': {'titulo': 'Para grabar ahora', 'resumen': 'El orden sugerido, uno por semana, con su referencia al lado',
            'items': [POR_TEMA[r] for r in ORDEN], 'variaciones': []},
  'jornada': {'orden': ORDEN, 'porque': PORQUE},
  'hechos': [],
  'ideas': IDEAS,
}
src = ('/* Guiones de diciembre 2026 · Betii Villanueva. Lo genera armar-tablero.py: no editar a mano.\n'
       '   Formatos medidos en otras cuentas del nicho el 2026-12-11. */\nwindow.GUIONES = ' + json.dumps(D, ensure_ascii=False, indent=1) + ';\n')
open('guiones.js', 'w', encoding='utf8').write(src)
print('ok', len(T), 'temas,', sum(1 + len(t['versiones']) for t in T), 'versiones')
