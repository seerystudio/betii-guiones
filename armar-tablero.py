"""Arma guiones.js del tablero de Betii Villanueva con el molde de los tableros de Sergio Rosa y Solmi.

    py armar-tablero.py

Cada tema va en tres FORMATOS distintos (POV, elegí cuál sos, storytelling, diálogo, mito contra realidad,
«así no funciona», ritual, texto sobre movimiento…). El reel de al lado es el ejemplo de ese formato en el
nicho, de OTRA cuenta, medido el 2026-12-11 contra la mediana de esa cuenta (@vale.medium: mediana ~4.600 en
264 reels). Nada de hablar a cámara de corrido. Ganchos con los marcos de banco-ganchos; guion con la curva de
deuda de guiones-virales; cierre PAZ. Las palabras de Betii salen de sus reels; sus videos NO son referencia.
Códigos de quién habla: V Betii · T la otra persona · E pregunta en off · P en pantalla · B imagen · O voz en off.
Nada de cifras ni promesas de curación; «A validar» = lo confirma Betii.
"""
import json

F = {  # formato: (nombre del formato, reel de ejemplo, de quién y cuánto rindió, cómo se graba)
 'pov': ('POV · te paran en la calle', 'DVec1PlkhXA',
         '«Ay, ¿vos sos Vale, la medium?» · @vale.medium, 802 mil vistas (175 veces su normal)',
         'La cámara es la persona que la para: camina detrás de ella, le toca el hombro y le habla desde atrás del celular. Betii contesta mirando a la cámara como si fuera esa persona. Afuera, una sola toma.'),
 'asi': ('«Así no funciona»', 'DMOP-R5t3Oe',
         '«Tengo línea directa con seres fallecidos. No, así no funciona» · @vale.medium, 337 mil vistas (74 veces su normal)',
         'Arranca diciendo la idea equivocada como si fuera cierta. Corte seco y «no, así no funciona». Después, imágenes de cómo es de verdad: velas, manos, una sesión.'),
 'mito': ('Mito contra realidad, dinámico', 'DNRMK5Fy4_A',
          '«No siempre se ve así…» · @vale.medium, 1 millón de vistas (219 veces su normal)',
          'Cortes cada dos o tres segundos. Primero lo que la gente se imagina (exagerado), después lo real: objetos, manos, ella. Voz en off y una palabra grande en pantalla por frase.'),
 'historia': ('Storytelling · cómo llegué', 'DOrb2TxktwS',
              '«La pregunta del millón: ¿cómo llegué a esto?» · @vale.medium, 490 mil vistas (107 veces su normal)',
              'Con el mate en la mano, cuenta un momento puntual (dónde estaba, qué pasó). Las imágenes cambian con el relato. Termina en lo que hace hoy.'),
 'caso': ('Storytelling · un caso', 'DK29IiJCRnb',
          '«¿Cuando partimos alguien nos recibe? Dejame que te cuente la historia de Marta» · @vale.medium, 1 millón de vistas',
          'Alguien le hace una pregunta y ella contesta con un caso real, sin nombre. Casi todo son imágenes de cosas con su voz; la cara aparece poco. El caso tiene un giro.'),
 'elegi': ('Elegí cuál sos', 'DRAkeppkkrt',
           '«Vale, si veo cosas… ¿y si escucho cosas?» · @vale.medium, 57 mil vistas (12 veces su normal)',
           'Arriba, dos o tres íconos que se van prendiendo uno por uno. Una voz en off pregunta «¿y si me pasa esto?» y ella dice cuál es. Quien mira se reconoce en una.'),
 'pregunta': ('Diálogo · la pregunta de otra', 'Dgu699ax-5P',
              '«¿Me voy a reencontrar con mi mamá?» · @vale.medium, 165 mil vistas (36 veces su normal)',
              'Dos sillas, de costado. Una amiga o una consultante pregunta algo suyo y Betii le contesta a ella, no a la cámara. Arranca con la pantalla partida y la pregunta en un cartel blanco.'),
 'caja': ('Respuesta a la caja de preguntas', 'DUHFkNREvcJ',
          '«¿Por qué siempre hablás de orden?» · @vale.medium, 196 mil vistas (43 veces su normal)',
          'Arranca con la pregunta real de la caja de historias en pantalla, sin nombre. Ella contesta corto con el mate en la mano; tres o cuatro imágenes de apoyo para que no sea un plano fijo.'),
 'ritual': ('Ritual · recibí este reiki', 'Dfx12LjBbYD',
            '«Por favor aceptá este reiki para…» · @funsanarte, 77 mil vistas (56 veces su normal)',
            'De frente, en silencio. Mueve las manos hacia la cámara, despacio, con música suave. Arriba, un texto que dice para qué es.'),
 'conmigo': ('Ritual · hacelo conmigo', 'DenBgoehc-F',
             '«Si te duele la cabeza… rezá conmigo» · @lacasadelcurandero, 359 mil vistas (10 veces su normal)',
             'Arranca nombrando lo que te pasa y te invita a hacerlo en el momento. Frases cortas, pausas de verdad y en pantalla lo que hay que hacer. Pide mirarlo otra vez.'),
 'texto': ('Texto sobre movimiento', 'DgNK3t5xFRZ',
           '«Tu cuello no está duro, está cansado de sostener» · @matutayogui, 148 mil vistas (14 veces su normal)',
           'Ella hace un movimiento simple sin hablar, en una toma corta que se repite. La frase o el texto va fijo en pantalla.'),
 'escrita': ('Historia en carteles', 'Da0XsuOR75G',
             '«Los secretos del sistema muchas veces tardan…» · @sanandomiarbol, 62 mil vistas (8 veces su normal)',
             'Sin voz. La historia en carteles blancos arriba y abajo imágenes reales: fotos viejas de familia (con permiso), una mesa puesta, unas manos.'),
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
  'el «cómo llegué» es el storytelling que más rinde en la cuenta de referencia y la historia de Betii tiene un momento claro para contar.', [
  ver('A', 'historia', '¿Cómo llega una docente a esto?', [
    L('0:00', 'V', 'Me preguntan mucho cómo llega una maestra de primaria a la biodescodificación.', 'Gancho: pregunta que la gente se hace (marco 7). Con el mate. En pantalla: ¿CÓMO LLEGUÉ A ESTO?'),
    L('0:04', 'V', 'Durante muchos años fui la mujer que se ocupaba de todos y de todo.', '¿Qué le pasó?'),
    L('0:08', 'B', 'Imágenes: la mesa puesta para cinco, la mochila del aula, el lavarropas.'),
    L('0:10', 'V', 'Mis hijas, mi casa, el aula. Le decía a todos que estaba bien.', '¿Y no lo estaba?'),
    L('0:14', 'V', 'Hasta que un día me di cuenta de que vivía en un lugar de supervivencia. No había lugar para mí.', 'El momento. ' + AV + ': si recuerda el día o la situación, contarla concreta'),
    L('0:21', 'V', 'Empecé mi trabajo personal. Y en ese camino aparecieron la biodescodificación y el reiki.', '¿Y qué cambió?'),
    L('0:27', 'V', 'Aprendí a elegirme, a poner límites, a saber qué es lo que quiero.', 'Reencuadre'),
    L('0:31', 'V', 'Hoy acompaño a mujeres que están donde yo estuve. Soy Betii, en San Pedro y online.')],
    PAZ,
    ['Me preguntan mucho cómo llega una maestra de primaria a la biodescodificación.', 'La pregunta que más me hacen: ¿cómo llegaste a esto?',
     'Durante muchos años fui la mujer que se ocupaba de todos y de todo.', 'No había lugar para mí. Y tardé años en darme cuenta.'],
    meta='Duración ≈35 s'),
  ver('B', 'pov', '«¿Vos sos Betii, la de la biodescodificación?»', [
    L('0:00', 'T', '(Le toca el hombro) Perdón, ¿vos sos Betii? ¿La de la biodescodificación?', 'Gancho: corte en el medio (marco hooks 5). En pantalla: POV: TE CRUZÁS A BETII EN SAN PEDRO'),
    L('0:03', 'V', 'Sí, soy yo. Hola.', '¿Qué le va a preguntar?'),
    L('0:04', 'T', '¿Y eso qué es? Mi amiga fue y no me supo explicar.'),
    L('0:07', 'V', 'Te pregunto qué te está pasando y buscamos juntas de dónde viene. Yo no te digo qué te pasa: lo encontrás vos.', '¿Y para quién es?'),
    L('0:14', 'T', '¿Y es para cualquiera?'),
    L('0:16', 'V', 'Para la que se ocupa de todos y de todo, y se olvidó de ella. Yo fui esa durante muchos años.', 'Reencuadre'),
    L('0:22', 'T', '¿Y dónde atendés?'),
    L('0:23', 'V', 'Acá, en San Pedro. Y online también.')],
    PAZ,
    ['Perdón, ¿vos sos Betii? ¿La de la biodescodificación?', 'POV: te cruzás a Betii en el súper y le preguntás lo que nunca te animaste.',
     '¿Vos sos la que hace reiki?'],
    meta='Duración ≈27 s'),
  ver('C', 'texto', 'Corriendo, con su historia escrita', [
    L('0:00', 'B', 'Ella corriendo por la costanera de San Pedro, una toma de ocho segundos que se repite.'),
    L('0:00', 'P', 'Durante muchos años fui la mujer que se ocupaba de todos y de todo.', 'Gancho: frase robada (marco hooks 1). Texto fijo arriba'),
    L('0:00', 'P', 'Mis hijas. Mi casa. El aula. Todos menos yo.'),
    L('0:00', 'P', 'Un día entendí que no estaba viviendo: estaba sobreviviendo.'),
    L('0:00', 'P', 'Hoy acompaño a mujeres a mirarse y a elegirse. Biodescodificación y reiki, en San Pedro y online.'),
    L('0:00', 'P', 'Soy Betii.')],
    PAZ,
    ['Durante muchos años fui la mujer que se ocupaba de todos y de todo.', 'Corría para llegar entera a la noche.', 'Todos menos yo.'],
    meta='Duración ≈8 s en loop'),
]))

# ── B-02 · «Nunca hice. ¿Cómo es?» ─────────────────────────────────────────────────────────────────
T.append(tema('B-02', '«Nunca hice. ¿Cómo es?»', 'para que se animen', 'A',
  'el POV de que te paren en la calle es el video con más vistas de la cuenta de referencia (802 mil) y la duda de «nunca hice» es la que más frena.', [
  ver('A', 'pov', '«Me da miedo, pero quiero ir»', [
    L('0:00', 'T', '(La alcanza caminando) ¡Betii! ¿Es verdad que en una sesión te dicen qué te pasa?', 'Gancho: corte en el medio. En pantalla: POV: NUNCA HICISTE Y TE DA MIEDO'),
    L('0:04', 'V', 'No, no. Esperá que te explico.', '¿Entonces qué pasa?'),
    L('0:06', 'V', 'Yo no vengo a decirte qué es lo que te pasa. Te pregunto.'),
    L('0:09', 'T', '¿Y si no sé qué contestar? Me da miedo, pero quiero ir.', '¿Y si no sabe?'),
    L('0:12', 'V', 'Está bien que te dé miedo. Lo que tiene que aparecer, aparece. Vos ya lo traés.', 'Reencuadre'),
    L('0:18', 'V', 'Yo te acompaño a escucharte. Y lo que encontramos, lo mirás vos.'),
    L('0:22', 'T', 'Bueno… ¿cómo te escribo?')],
    PAZ,
    ['¿Es verdad que en una sesión te dicen qué te pasa?', 'POV: nunca hiciste biodescodificación y te cruzás a Betii.', 'Me da miedo, pero quiero ir.'],
    meta='Duración ≈25 s'),
  ver('B', 'asi', '«Te acostás y te dicen qué te pasa. No, así no funciona»', [
    L('0:00', 'V', 'Llegás, te acostás y yo te digo qué te pasa.', 'Gancho: frase robada, dicha como si fuera cierta (marco 1)'),
    L('0:03', 'V', 'No. Así no funciona.', 'Corte seco. En pantalla: ASÍ NO FUNCIONA'),
    L('0:05', 'B', 'Dos tazas sobre la mesa. Luz de ventana.', '¿Entonces cómo es?'),
    L('0:06', 'O', 'Te pregunto. ¿Qué te está pasando? ¿Desde cuándo? ¿Qué sentiste?'),
    L('0:11', 'B', 'Sus manos, una hoja, una lapicera.'),
    L('0:12', 'O', 'Y lo que aparece no te lo traigo yo. Ya lo traías vos.', 'Reencuadre'),
    L('0:16', 'B', 'Las manos sobre la camilla.'),
    L('0:17', 'O', 'Si querés, cerramos con reiki. Y te vas con algo tuyo para mirar en casa.'),
    L('0:22', 'V', 'Así sí funciona.', 'Cierra el loop del gancho')],
    PAZ,
    ['Llegás, te acostás y yo te digo qué te pasa.', 'La biodescodificación es que alguien te adivine lo que te pasa. No, así no funciona.',
     'Vas una vez y se te pasa todo. No.'],
    meta='Duración ≈25 s'),
  ver('C', 'pregunta', '«Nunca hice. ¿Qué pasa en una sesión?»', [
    L('0:00', 'T', 'Nunca hice biodescodificación y me da un poco de miedo. ¿Qué pasa en una sesión?', 'Gancho: pregunta que solo se hace la afectada (marco hooks 6). Cartel blanco arriba'),
    L('0:04', 'V', 'Esto me lo preguntan mucho. Quedate tranquila: no vengo a decirte qué es lo que te pasa.'),
    L('0:09', 'V', 'Te pregunto. ¿Qué te está pasando? ¿Desde cuándo?'),
    L('0:13', 'T', '¿Y si no sé qué decir?'),
    L('0:15', 'V', 'Lo que tiene que aparecer, aparece. Vos ya lo traés.', 'Reencuadre'),
    L('0:19', 'V', 'Yo te acompaño a escucharte.')],
    PAZ,
    ['Nunca hice biodescodificación. ¿Qué pasa en una sesión?', '¿Tengo que contarte toda mi vida?', '¿Y si no sé qué decir?'],
    meta='Duración ≈22 s'),
]))

# ── B-03 · «Dejá, yo lo hago» ──────────────────────────────────────────────────────────────────────
T.append(tema('B-03', '«Dejá, yo lo hago»', 'para traer gente nueva', 'A',
  'el «elegí cuál sos» hace que quien mira se busque en la pantalla, y la frase es de las que todas decimos.', [
  ver('A', 'elegi', '¿Cuál de las tres sos?', [
    L('0:00', 'E', 'Betii, ¿y si siempre digo «dejá, yo lo hago»?', 'Gancho: frase robada en boca de otra (marco 1). Arriba, tres íconos: «DEJÁ, YO LO HAGO» · «NO ME MOLESTA» · «ESTOY BIEN»'),
    L('0:03', 'V', 'Sos la que no sabe pedir. Aprendiste que si no lo hacías vos, no te iban a querer.', 'Se prende el primer ícono. ¿Y las otras?'),
    L('0:09', 'E', '¿Y si digo «no me molesta» cuando sí me molesta?'),
    L('0:11', 'V', 'Sos la que no pone límites. Tragás para que no haya lío.', 'Segundo ícono'),
    L('0:15', 'E', '¿Y si a todo contesto «estoy bien»?'),
    L('0:17', 'V', 'Sos la que vive en supervivencia. Y te lo digo porque yo fui las tres.', 'Tercer ícono. Reencuadre: no son defectos, son formas de sobrevivir'),
    L('0:23', 'V', 'No son defectos. Son formas de sobrevivir que aprendiste. Y se pueden mirar.')],
    'Si te reconociste en alguna, escribime PAZ y te cuento cómo lo trabajamos.',
    ['Betii, ¿y si siempre digo «dejá, yo lo hago»?', '¿Cuál de estas tres frases decís vos?', '«Dejá, yo lo hago.» «No me molesta.» «Estoy bien.»'],
    meta='Duración ≈27 s'),
  ver('B', 'texto', 'Los hombros que sostienen a todos', [
    L('0:00', 'B', 'Ella de espaldas, sube los hombros hasta las orejas y los suelta despacio. Una sola toma.'),
    L('0:00', 'P', 'No estás cansada de hacer. Estás cansada de hacerlo sola.', 'Gancho: contracorriente (marco 1 de banco-ganchos). Frase fija todo el video'),
    L('0:06', 'P', 'Soltá los hombros. Ahora.', 'Segunda línea, más chica')],
    'Si sos la que se ocupa de todos y de todo, escribime PAZ.',
    ['No estás cansada de hacer. Estás cansada de hacerlo sola.', 'Tus hombros no son para sostener a todos.', '«Dejá, yo lo hago.» ¿Cuántas veces hoy?'],
    meta='Duración ≈12 s'),
  ver('C', 'caso', 'La que no podía pedir ni un vaso de agua', [
    L('0:00', 'E', 'Betii, ¿por qué me cuesta tanto pedir ayuda?', 'Gancho: pregunta + caso (marco 11, sin inventar). Arranca con imagen: una mesa después de la cena'),
    L('0:03', 'V', 'Dejame que te cuente lo de una mujer que vino a verme. Le cambio el nombre.', 'Caso real, sin datos. ' + AV),
    L('0:06', 'B', 'Platos apilados, unas manos lavando.'),
    L('0:07', 'O', 'Se ocupaba de todo: de los chicos, de su mamá, del trabajo. Y nunca pedía nada.', '¿Por qué?'),
    L('0:12', 'O', 'Le pregunté cuándo había aprendido que pedir estaba mal. Se quedó callada.'),
    L('0:16', 'O', 'Y me dijo: «En mi casa, la que pedía molestaba».', 'El giro. Solo si pasó. ' + AV),
    L('0:20', 'B', 'Betii, de frente.'),
    L('0:21', 'V', 'Hacerlo sola no es ser fuerte. A veces es lo que aprendiste para que te quieran.', 'Reencuadre')],
    PAZ,
    ['¿Por qué me cuesta tanto pedir ayuda?', '«En mi casa, la que pedía molestaba.»', 'Dejame que te cuente lo de una mujer que no podía pedir nada.'],
    meta='Duración ≈27 s'),
]))

# ── B-04 · ¿Qué necesitabas en ese momento? ────────────────────────────────────────────────────────
T.append(tema('B-04', '¿Qué necesitabas en ese momento?', 'para que comenten', 'A',
  'el «hacelo conmigo» hace que la gente se quede hasta el final y comente lo que le salió.', [
  ver('A', 'conmigo', 'Hacelo conmigo: una pregunta', [
    L('0:00', 'V', 'Si hoy te enojaste o te angustiaste y no sabés por qué, hacelo conmigo. Cerrá los ojos.', 'Gancho: le habla a la afectada (marco 6). En pantalla: HACELO CONMIGO'),
    L('0:05', 'V', 'Pensá en ese momento. Dónde estabas. Quién estaba.'),
    L('0:09', 'B', 'Silencio de tres segundos. Ella con los ojos cerrados.', '¿Qué viene?'),
    L('0:12', 'V', 'Ahora preguntate: ¿qué necesitabas en ese momento?', 'En pantalla: ¿QUÉ NECESITABAS EN ESE MOMENTO?'),
    L('0:17', 'B', 'Silencio de tres segundos.'),
    L('0:20', 'V', 'Lo que aparece no te lo traigo yo. Ya lo traías vos.', 'Reencuadre'),
    L('0:24', 'V', 'Miralo otra vez esta noche, antes de dormir.')],
    'Escribí en los comentarios la palabra que te salió. Y si querés mirarla conmigo, escribime PAZ.',
    ['Si hoy te enojaste y no sabés por qué, hacelo conmigo.', 'Un minuto. Una pregunta. Y una palabra.', 'Esto que vas a hacer ahora lo hago en las sesiones.'],
    meta='Duración ≈28 s'),
  ver('B', 'caja', '«Me enojo por todo»', [
    L('0:00', 'P', 'Pregunta de la caja: «Últimamente me enojo por todo, hasta con mis hijos. ¿Qué me pasa?»', 'Gancho: la pregunta real de una seguidora (marco 6). Sin nombre. ' + AV + ': usar una pregunta que le hayan hecho de verdad'),
    L('0:03', 'V', 'Te contesto con una pregunta. La última vez que te enojaste, ¿qué pasó?', 'Con el mate'),
    L('0:08', 'B', 'Imagen: un celular con un mensaje sin contestar.'),
    L('0:09', 'V', 'Muchas veces el enojo no es por lo que pasó. Es por lo que necesitábamos y no llegó.', 'Reencuadre'),
    L('0:15', 'B', 'Imagen: sus manos alrededor de la taza.'),
    L('0:16', 'V', 'Preguntate: ¿qué necesitabas en ese momento? Ahí empieza.')],
    PAZ,
    ['«Últimamente me enojo por todo.»', 'Me preguntaron esto en historias y te lo contesto acá.', '¿Te enojás con los que más querés?'],
    meta='Duración ≈22 s'),
  ver('C', 'pregunta', '«Me enojo por todo. ¿Qué hago?»', [
    L('0:00', 'T', 'Últimamente me enojo por todo. ¿Qué hago?', 'Gancho: pregunta de la afectada (marco 6). Cartel blanco arriba'),
    L('0:03', 'V', 'Pensá en la última vez. ¿Qué pasó?'),
    L('0:06', 'T', 'Mi hija no me contestó un mensaje.'),
    L('0:08', 'V', '¿Y qué necesitabas en ese momento?'),
    L('0:11', 'T', '(Se queda pensando) Que me tengan en cuenta.'),
    L('0:15', 'V', 'Ahí está. No era el mensaje. El enojo te estaba mostrando algo.', 'Reencuadre'),
    L('0:20', 'V', 'Animate a escucharte. Con esa pregunta alcanza para empezar.')],
    PAZ,
    ['Últimamente me enojo por todo. ¿Qué hago?', '¿Por qué me enojo por cosas que no tienen importancia?', '¿Es normal enojarme con los que más quiero?'],
    meta='Duración ≈24 s'),
]))

# ── B-05 · Reiki ───────────────────────────────────────────────────────────────────────────────────
T.append(tema('B-05', 'Recibí este reiki', 'para gente nueva', 'A',
  'el reiki a cámara en silencio es lo que más se disparó en el nicho (56 veces su normal) y es lo que ella hace.', [
  ver('A', 'ritual', 'Reiki para soltar el cansancio de sostener', [
    L('0:00', 'P', 'Si llegaste hasta acá, recibí este reiki para soltar el cansancio de sostener a todos.', 'Gancho: impacto visual + le habla a la afectada (marcos 12 y 6). Texto fijo arriba'),
    L('0:00', 'B', 'Ella, de frente, cierra los ojos y lleva las manos hacia la cámara. Movimientos lentos, en silencio.'),
    L('0:15', 'B', 'Abre los ojos y apoya las manos en el pecho.'),
    L('0:18', 'P', 'Quedate respirando un momento.')],
    'Si sentiste algo, escribime PAZ y te cuento cómo es una sesión.',
    ['Si llegaste hasta acá, recibí este reiki.', 'Este reiki es para la que sostiene a todos.', 'Frená un minuto y recibí esto.'],
    meta='Duración ≈20 s'),
  ver('B', 'mito', 'No siempre se ve así el reiki', [
    L('0:00', 'B', 'Imagen exagerada: luces de colores, humo, música mística.', 'Gancho: contracorriente (marco 1). En pantalla: NO SIEMPRE SE VE ASÍ'),
    L('0:02', 'O', 'Cuando pensamos en reiki, imaginamos algo así.'),
    L('0:04', 'B', 'Corte: luz de ventana, una manta, sus manos quietas.', '¿Entonces cómo es?'),
    L('0:05', 'O', 'La verdad es que se parece más a esto.'),
    L('0:07', 'B', 'Sus manos sobre los hombros de alguien (con permiso).'),
    L('0:08', 'O', 'Te acostás. No tenés que contar nada. No tenés que hacer nada.'),
    L('0:12', 'B', 'Un mate, una vela.'),
    L('0:13', 'O', 'Para muchas mujeres es la primera hora en mucho tiempo en que nadie les pide nada.', 'Reencuadre. ' + AV),
    L('0:18', 'V', 'Y eso, a veces, es lo que más falta hace.')],
    PAZ,
    ['No siempre se ve así el reiki.', 'Cuando pensamos en reiki, imaginamos esto.', 'El reiki no es magia. Es otra cosa.'],
    meta='Duración ≈22 s'),
  ver('C', 'pov', '«¿Vos hacés reiki? ¿Eso para qué sirve?»', [
    L('0:00', 'T', '(Le toca el hombro) Perdón, ¿vos hacés reiki? ¿Eso para qué sirve?', 'Gancho: corte en el medio. En pantalla: POV: NO SABÉS QUÉ ES EL REIKI'),
    L('0:04', 'V', '¿Querés que te cuente en serio?', '¿Qué va a decir?'),
    L('0:06', 'V', 'Es una hora en la que te acostás y recibís. No tenés que contar nada.'),
    L('0:10', 'T', '¿Y qué se siente?'),
    L('0:12', 'V', 'Cada una lo siente distinto. Hay quien siente calor, hay quien se duerme.'),
    L('0:16', 'T', '¿Y si no siento nada?'),
    L('0:18', 'V', 'Está bien también. No hay que hacer nada: solo recibir.', 'Reencuadre')],
    PAZ,
    ['¿Vos hacés reiki? ¿Eso para qué sirve?', 'POV: tu amiga te dice que hace reiki y no sabés qué es.', '¿Y si no siento nada?'],
    meta='Duración ≈22 s'),
]))

# ── B-06 · Lo que se hereda ────────────────────────────────────────────────────────────────────────
T.append(tema('B-06', 'Lo que viene de tu mamá y de tu abuela', 'para que la conozcan', 'A',
  'el caso con giro es el formato del video de un millón de la cuenta de referencia, y la herencia es lo propio de la biodescodificación.', [
  ver('A', 'caso', 'La que repetía lo de su mamá', [
    L('0:00', 'E', 'Betii, ¿de verdad lo de la familia se repite?', 'Gancho: pregunta + caso (marco 11, sin inventar). Arranca con una foto vieja sobre la mesa'),
    L('0:03', 'V', 'Dejame que te cuente lo de una mujer que vino a verme. Le cambio el nombre.', 'Caso real, sin datos. ' + AV),
    L('0:06', 'O', 'No entendía por qué vivía cansada.', '¿Por qué?'),
    L('0:08', 'B', 'Unas manos que ordenan una mesa.'),
    L('0:09', 'O', 'Le pregunté cómo era su mamá. «Hacía todo sola», me dijo. «Nunca se quejaba.»'),
    L('0:14', 'O', 'Y ahí se escuchó. Estaba repitiendo la historia de su mamá.', 'El giro'),
    L('0:18', 'B', 'Betii, de frente.'),
    L('0:19', 'V', 'Lo que no se mira se repite. Mirarlo es el primer paso para elegir distinto.', 'Reencuadre')],
    PAZ,
    ['¿De verdad lo de la familia se repite?', '«Hacía todo sola. Nunca se quejaba.»', '¿Te parecés a tu mamá en lo que no te gusta?'],
    meta='Duración ≈25 s'),
  ver('B', 'elegi', '¿De quién lo aprendiste?', [
    L('0:00', 'E', 'Betii, ¿y si me cuesta pedir ayuda?', 'Gancho: pregunta de la afectada. Arriba, tres íconos: MAMÁ · ABUELA · PAPÁ'),
    L('0:03', 'V', 'Preguntate quién en tu familia tampoco pedía.', 'Se prende un ícono. ¿Y si es otra cosa?'),
    L('0:07', 'E', '¿Y si me cuesta decir que no?'),
    L('0:09', 'V', 'Fijate quién decía que sí a todo para que no hubiera lío.', 'Segundo ícono'),
    L('0:13', 'E', '¿Y si siempre estoy cansada?'),
    L('0:15', 'V', 'Pensá quién en tu casa nunca se sentaba.', 'Tercer ícono'),
    L('0:18', 'V', 'Lo que no se mira se repite. Pero se puede mirar.', 'Reencuadre')],
    'Si te reconociste en alguna, escribime PAZ.',
    ['¿De quién aprendiste a no pedir ayuda?', 'Mamá, abuela o papá: ¿de quién lo traés?', '¿Y si me cuesta decir que no?'],
    meta='Duración ≈22 s'),
  ver('C', 'escrita', 'Tres mujeres que se ocupaban de todos', [
    L('0:00', 'P', 'Mi abuela se ocupaba de todos.', 'Gancho: impacto visual (marco 12). Cartel blanco arriba; abajo una foto vieja de familia, con permiso. ' + AV),
    L('0:03', 'P', 'Mi mamá se ocupaba de todos.', 'Abajo: una mesa puesta para muchos'),
    L('0:06', 'P', 'Yo me ocupaba de todos.', 'Abajo: sus manos sirviendo'),
    L('0:09', 'P', 'Nadie nos dijo que había otra forma.'),
    L('0:12', 'P', 'Lo que no se mira se repite.', 'Reencuadre'),
    L('0:15', 'P', 'Yo elegí mirarlo. Para que la historia cambie conmigo.')],
    PAZ,
    ['Mi abuela se ocupaba de todos. Mi mamá también. Yo también.', 'Lo que no se mira se repite.', '¿De quién aprendiste a no pedir ayuda?'],
    meta='Duración ≈18 s'),
]))

# ── Ideas para lo que sigue: más formatos que se salieron de escala en el nicho ────────────────────
IDEAS = {'n': 7, 'titulo': 'Ideas para lo que sigue', 'resumen': 'Más formatos que funcionaron en el rubro. Si te gusta alguno, tocá «Lo haría»',
         'labels': ['Cómo es', 'Cómo lo harías vos', 'Qué pide'], 'items': [
  {'id': 'DRLN-bZjPjR', 'formato': 'La pregunta a la comunidad', 'cuenta': '@vale.medium', 'datos': '710 mil vistas · 155 veces su normal',
   'tags': ['historias', 'comunidad'],
   'mecanica': ['Cuenta que hizo una pregunta en historias y cuántas respuestas le llegaron.', 'Lo que aprendió leyéndolas, y una pregunta para quien mira.'],
   'ideas': ['Preguntar en historias: «¿Qué es lo que más te cuesta pedir?», y armar el reel con lo que contesten.'],
   'pide': 'Hacer la pregunta en historias una semana antes.'},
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
  'titulo': 'Los primeros seis, en formatos que funcionan.',
  'intro': [
    'Seis videos, uno por semana. Cada uno está escrito en tres formatos distintos (A, B y C): POV, elegí cuál sos, storytelling, diálogo, mito contra realidad, ritual, texto sobre un movimiento. Elegí el que te salga más natural.',
    'Al lado de cada guion está el ejemplo de ese formato en otra cuenta del rubro, con cuántas veces superó lo normal de esa cuenta. Casi todos son de @vale.medium, que tiene la comunidad que vos querés tener.',
    'Ninguno es hablar a cámara de corrido. Varios se graban con otra persona: una amiga que te para en la calle o que te pregunta sentada al lado.',
    'Las frases salen de lo que vos ya dijiste: «la mujer que se ocupaba de todos y de todo», «no había lugar para mí», «aprendí a elegirme», «no vengo a decirte qué es lo que te pasa», «¿qué necesitabas en ese momento?».',
    'Todos los textos se pueden cambiar: tocá cualquier frase y escribí encima. Se guarda solo. Abajo de cada guion hay otros arranques y cierres para elegir.',
    'Lo marcado «A validar» es algo que solo vos sabés (los casos tienen que ser reales y sin datos). Ninguno promete curar nada ni lleva cifras.',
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
