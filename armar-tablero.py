"""Arma guiones.js del tablero de Betii Villanueva con el molde de los tableros de Sergio Rosa y Solmi.

    py armar-tablero.py

Fuente: vault-obsidian-git/clientes/betii-villanueva/REELS-2026-12.md y las transcripciones de sus propios
reels (presentación 18-03, «la mujer que se ocupaba de todos» 27-02, colabs con @fer.porta.coach) y del video
del 09-12 («Nunca hice. ¿Cómo es?»). Las frases van con sus palabras: lo que está entre «» lo dijo ella.
Códigos de quién habla: V a cámara · E pregunta en off · P en pantalla · C chat · B imagen · O voz en off ·
T el entrenador. Nada de cifras ni promesas de curación; «A validar» = lo confirma Betii.
"""
import json

F = {  # formato: (mecánica, reel de referencia, de quién, cómo se graba)
 'historia': ('su historia a cámara', 'DVRpJ3bkhQd', '«Durante muchos años fui la mujer que se ocupaba de todos» · el reel de Betii del 27-02',
              'Selfie, plano cerrado, en casa con luz de ventana. Se dice de corrido, sin leer: mejor dos o tres tomas que una perfecta.'),
 'cocinando': ('mientras cocina', 'DWCmEnFjhkY', 'Su presentación del 18-03, grabada «mientras estaba cocinando» · 1.542 vistas',
               'El celular apoyado en la mesada; ella cocina y habla. Que se vea la cocina de verdad, sin ordenar de más.'),
 'corriendo': ('recién termina de correr', 'DUjS2KTEpxa', 'Sus colabs con @fer.porta.coach: cuerpo y emoción · 4.391 vistas, lo mejor de la cuenta',
               'Afuera, celular en la mano, recién termina de correr y todavía le falta el aire. Una sola toma caminando.'),
 'frase': ('frase que decimos, dada vuelta', 'Dc1v5rRuYyV', '«Me da igual» · @pame.sanar, 202 mil vistas (su normal: unas 2 mil)',
           'Selfie en casa, una toma, sin música ni subtítulos de colores. Arranca con la frase dicha como se dice en la vida, no actuada.'),
 'eleccion': ('la pregunta que nadie te hace', 'Dd9Fbh0xEQD', '«Qué incómoda puede resultar una mujer…» · @pame.sanar, 147 mil vistas',
              'Selfie en casa, plano cerrado. Se dice despacio, con pausas. Nada en pantalla salvo la frase del arranque.'),
 'dosCapas': ('dos capas: lo que decís y lo que te pasa', 'Dgs25BgpD3E', '«¿Cuántas cosas dejaste de hacer sola por la ansiedad?» · @carladiazdesanacion',
              'Ella sonríe y dice lo de afuera; el texto en pantalla dice lo de adentro. Se edita en CapCut con texto blanco simple.'),
 'whatsapp': ('el mensaje de WhatsApp', '', 'Su video del 09-12 («Nunca hice. ¿Cómo es?»), todavía sin publicar',
              'Un segundo con el mensaje en pantalla (recreado, sin nombre ni número) y después ella a cámara contestándolo.'),
 'chat': ('chat en pantalla', 'Dgs25BgpD3E', 'Pregunta directa a quien mira · @carladiazdesanacion',
          'El chat armado en CapCut ocupa la pantalla y se lee solo; ella aparece al final, a cámara, para el cierre.'),
 'silla': ('la silla vacía', 'DWCmEnFjhkY', 'Su espacio de trabajo · presentación del 18-03',
           'Abre con la silla donde se sienta quien viene, vacía. Ella entra en cuadro y se sienta en la de enfrente.'),
 'ejercicio': ('ejercicio para hacer mientras mirás', 'DgrxQtjhTml', '«Te regalo este ejercicio para lograr la calma» · @carladiazdesanacion',
               'A cámara, plano cerrado, con pausas de verdad: el silencio es parte del ejercicio. Celular apoyado, nada de cortes rápidos.'),
 'hoja': ('hoja y lapicera', 'DgrxQtjhTml', 'Ejercicio guiado · @carladiazdesanacion',
          'Cenital de la mesa: la hoja, la lapicera y sus manos. Se escucha su voz; la cara aparece solo al final.'),
 'off': ('voz en off, sin cara', 'DUojVn-kk3V', 'Su voz sobre imágenes de ella · colab del 11-02',
         'Se graba la voz aparte, tranquila. Imágenes: el mate, las zapatillas, la ventana, las manos. Ninguna de banco ni de IA.'),
 'colab': ('colab con el entrenador', 'DUjS2KTEpxa', '«Entrenás y entrenás, pero hay algo que no cambia» · con @fer.porta.coach, 4.391 vistas',
           'Los dos de pie en el gimnasio o en la plaza, plano medio. Él pregunta, ella contesta corto. Dos tomas por respuesta.'),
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
T.append(tema('B-01', 'Presentación: la mujer que se ocupaba de todos', 'para fijar', 'A',
  'su historia a cámara es lo que mejor le rindió sola (el reel del 27-02 y la presentación del 18-03), y arranca con una frase suya.', [
  ver('A', 'historia', 'Fui la mujer que se ocupaba de todos', [
    L('0:00', 'V', 'Durante muchos años fui la mujer que se ocupaba de todos y de todo.', 'Arranque · en pantalla: DE TODOS Y DE TODO'),
    L('0:05', 'V', 'Mis tres hijas, mi casa, el aula. Soy docente de primaria y me encanta.', 'Sigue siendo docente: lo dijo en marzo. ' + AV),
    L('0:10', 'V', 'Pero un día me di cuenta de que vivía en un lugar de supervivencia. No había lugar para mí.'),
    L('0:16', 'V', 'No me estaba mirando. No me estaba eligiendo.'),
    L('0:20', 'V', 'Hice mucho trabajo personal, en mi historia, en mi vida. Así llegué a la biodescodificación y al reiki.'),
    L('0:27', 'V', 'Aprendí a elegirme, a poner límites, a saber qué es lo que quiero.'),
    L('0:31', 'V', 'Hoy acompaño a mujeres a mirarse y a elegirse. Presencial en San Pedro u online.', 'En pantalla: PRESENCIAL EN SAN PEDRO U ONLINE'),
    L('0:37', 'V', 'Soy Betii.')],
    PAZ,
    ['Durante muchos años fui la mujer que se ocupaba de todos y de todo.', 'No había lugar para mí. Y tardé años en darme cuenta.',
     'Vivía en un lugar de supervivencia y le decía a todos que estaba bien.', 'Soy docente, mamá de tres hijas, y durante años no me estaba eligiendo.'],
    meta='Duración ≈40 s'),
  ver('B', 'cocinando', 'Mientras cocino te cuento quién soy', [
    L('0:00', 'V', 'Estoy cocinando, como todas las noches, y me dieron ganas de contarte quién soy.', 'Arranque · ella revolviendo la olla'),
    L('0:05', 'V', 'Soy Betiana Villanueva. Docente de primaria, mamá de tres hijas maravillosas.'),
    L('0:10', 'V', 'Y durante muchos años fui la que se ocupaba de todos. Menos de mí.'),
    L('0:15', 'V', 'Hasta que entendí que estar para todos me hacía vivir en supervivencia.'),
    L('0:20', 'V', 'Hice la formación en biodescodificación y reiki. Y este año sentí que tenía que mostrarme.'),
    L('0:27', 'V', 'Acompaño a mujeres que están donde yo estuve. Presencial en San Pedro u online.'),
    L('0:33', 'B', 'Sirve el plato, mira a cámara y sonríe.')],
    PAZ,
    ['Estoy cocinando, como todas las noches, y me dieron ganas de contarte quién soy.', 'Mientras se hace la cena, te cuento algo de mí.',
     'Cocino para cinco desde hace años. Para mí, recién ahora.'],
    meta='Duración ≈35 s'),
  ver('C', 'corriendo', 'Corría para llegar entera a la noche', [
    L('0:00', 'V', 'Hubo una época en que salía a correr para llegar entera a la noche.', 'Arranque · frena de correr, agitada'),
    L('0:05', 'V', 'Me ocupaba de todos y de todo. Y en algún lugar, no había lugar para mí.'),
    L('0:11', 'B', 'Corte: ya en casa, con el mate.'),
    L('0:12', 'V', 'Desde mi mirada, el cuerpo frena para protegerse. Y el mío me estaba avisando.', 'Frase de su colab: «la biología frena porque lo hace para protegerse»'),
    L('0:18', 'V', 'Ahí empecé mi trabajo personal. Biodescodificación, reiki. Aprendí a elegirme.'),
    L('0:25', 'V', 'Hoy acompaño a mujeres a mirarse y a sanar. Soy Betii, en San Pedro y online.')],
    PAZ,
    ['Hubo una época en que salía a correr para llegar entera a la noche.', 'Corría todas las mañanas. No era por la salud.',
     'El kilómetro en que quise abandonar no fue por las piernas.'],
    meta='Duración ≈30 s'),
]))

# ── B-02 · Cómo es una sesión (su video del 09-12) ────────────────────────────────────────────────
T.append(tema('B-02', '«Nunca hice. ¿Cómo es?»', 'para que se animen', 'A',
  'es su video del 09-12, recortado: la idea ya la tuvo ella y el arranque es un mensaje real de WhatsApp.', [
  ver('A', 'whatsapp', 'El mensaje que más me llega', [
    L('0:00', 'C', 'Nunca hice. ¿Cómo es?', 'Arranque · el mensaje en pantalla 1 segundo'),
    L('0:01', 'V', '«Nunca hice, ¿cómo es?» Así son los mensajes que me llegan por WhatsApp. Te cuento.'),
    L('0:05', 'V', 'Llegás y te pregunto qué te trae acá. Me contás a tu ritmo.', 'En pantalla: A TU RITMO'),
    L('0:10', 'V', 'Yo te acompaño, te escucho, y a veces te pregunto: ¿qué necesitabas en ese momento?'),
    L('0:16', 'V', 'No vengo a decirte qué es lo que te pasa. Te propongo que lo miremos juntas.', 'En pantalla: NO VENGO A DECIRTE LO QUE TE PASA'),
    L('0:21', 'V', 'Animate a escucharte.')],
    'Si nunca hiciste y te da curiosidad, escribime PAZ.',
    ['«Nunca hice, ¿cómo es?» Así son los mensajes que me llegan por WhatsApp.', 'Lo que más frena no es la plata. Es no saber a qué entrás.',
     'Si nunca hiciste una sesión, esto es lo que pasa adentro.'],
    meta='Duración ≈25 s'),
  ver('B', 'silla', 'La silla de enfrente', [
    L('0:00', 'B', 'Su espacio: la silla donde se sienta quien viene, vacía.', 'Arranque · medio segundo sin hablar'),
    L('0:01', 'V', 'Esta es tu silla. Y lo único que tenés que hacer es sentarte.', 'Ella entra en cuadro y se sienta enfrente'),
    L('0:05', 'V', 'Te pregunto qué te trae. Me contás a tu ritmo. Nadie te apura.'),
    L('0:10', 'V', 'Miramos situaciones. Y te pregunto: ¿qué necesitabas en ese momento?'),
    L('0:16', 'V', 'No vengo a decirte qué es lo que te pasa. Lo miramos juntas.'),
    L('0:21', 'V', 'Presencial acá, en San Pedro, o por videollamada.', AV + ': que el espacio se pueda filmar')],
    'Si nunca hiciste y te da curiosidad, escribime PAZ.',
    ['Esta es tu silla. Y lo único que tenés que hacer es sentarte.', 'Esto es todo lo que hay en una sesión: dos sillas.',
     'No te voy a hacer nada. Vamos a hablar.']),
  ver('C', 'chat', 'Las dudas por WhatsApp', [
    L('0:00', 'C', 'Hola Betii. Nunca hice. ¿Cómo es?', 'Arranque · el chat ocupa la pantalla'),
    L('0:02', 'C', 'Llegás, te pregunto qué te trae acá y me contás a tu ritmo.', 'Respuesta de Betii en el chat'),
    L('0:06', 'C', '¿Y vos qué me decís?'),
    L('0:08', 'C', 'No vengo a decirte qué es lo que te pasa. Te propongo que lo miremos juntas.'),
    L('0:12', 'C', '¿Tengo que preparar algo?'),
    L('0:14', 'C', 'Nada. Animate a escucharte.', AV),
    L('0:17', 'V', 'Así de simple. Si tenés la misma duda, preguntame.', 'Ella a cámara')],
    'Si nunca hiciste y te da curiosidad, escribime PAZ.',
    ['«Hola Betii. Nunca hice. ¿Cómo es?»', 'Me llegan muchos mensajes así. Te muestro qué contesto.'],
    meta='Duración ≈20 s'),
]))

# ── B-03 · La que se ocupa de todo ───────────────────────────────────────────────────────────────
T.append(tema('B-03', '«Dejá, yo lo hago»', 'para traer gente nueva', 'A',
  'la frase literal dada vuelta es el formato de los dos reels de @pame.sanar de 202 y 147 mil vistas, y le habla justo a su clienta.', [
  ver('A', 'frase', '«Dejá, yo lo hago»', [
    L('0:00', 'V', '«Dejá, yo lo hago.» ¿Cuántas veces lo dijiste hoy?', 'Arranque · doblando ropa, mira a cámara'),
    L('0:04', 'V', 'Parece amabilidad. Pero fijate cuándo sale.'),
    L('0:08', 'V', 'Sale cuando el otro tarda. Cuando lo hace distinto. Cuando pedir ayuda te cansa más que hacerlo sola.'),
    L('0:15', 'V', 'Y así te volvés la mujer que se ocupa de todos y de todo. Yo también lo fui.'),
    L('0:20', 'V', 'Hoy probá algo: la próxima vez que esté por salirte, no la digas. Y fijate qué sentís en el cuerpo.', 'En pantalla: HOY: NO LA DIGAS'),
    L('0:28', 'B', 'Alguien le habla fuera de cuadro; ella abre la boca, se calla y sonríe.')],
    'Si querés mirar de dónde viene, escribime PAZ.',
    ['«Dejá, yo lo hago.» ¿Cuántas veces lo dijiste hoy?', '«Dejá, yo puedo.» Sí, ya sabemos que podés.',
     'Si decís «dejá, yo lo hago» más de una vez por día, esto es para vos.'],
    ['Si querés mirar de dónde viene, escribime PAZ.', 'Si te reconociste, comentá PAZ y te escribo.']),
  ver('B', 'dosCapas', '«No, está bien»', [
    L('0:00', 'V', '¿Yo? No, está bien. Dejá, yo lo hago.', 'Arranque · sonriendo · en pantalla: «estoy agotada»'),
    L('0:03', 'V', 'No, no me molesta.', 'En pantalla: «sí me molesta»'),
    L('0:05', 'V', 'Tranqui, yo me ocupo.', 'En pantalla: «nadie me preguntó si podía»'),
    L('0:08', 'B', 'Corte. Ella, seria, a cámara.'),
    L('0:09', 'V', 'Durante años hablé así. Vivía en un lugar de supervivencia y no había lugar para mí.'),
    L('0:15', 'V', 'Aprendí a elegirme. A poner límites. Y se empieza por una frase: la próxima vez, no digas «dejá».')],
    'Si te reconociste, escribime PAZ.',
    ['¿Yo? No, está bien. Dejá, yo lo hago.', 'Lo que digo / lo que me pasa.'],
    meta='Duración ≈22 s'),
  ver('C', 'eleccion', 'Nadie te pregunta a vos', [
    L('0:00', 'V', 'Te ocupás de todos. ¿Hace cuánto que nadie te pregunta qué querés vos?', 'Arranque'),
    L('0:05', 'V', 'Y si te lo preguntan, contestás «me da igual».'),
    L('0:08', 'V', 'Yo también. No sabía dónde estaba lo que me gustaba, lo que quería, lo que deseaba.'),
    L('0:15', 'V', 'Eso no es ser buena. Es vivir en supervivencia.'),
    L('0:19', 'V', 'Hoy hacé una sola cosa: elegí algo antes de saber qué quieren los demás. Algo chiquito.')],
    'Si te resuena, escribime PAZ.',
    ['¿Hace cuánto que nadie te pregunta qué querés vos?', '«Me da igual.» ¿Seguro?'],
    meta='Duración ≈25 s'),
]))

# ── B-04 · Mini sesión ───────────────────────────────────────────────────────────────────────────
T.append(tema('B-04', '¿Qué necesitabas en ese momento?', 'para que comenten', 'A',
  'el ejercicio que se contesta en comentarios es lo que más comentarios trae en el rubro (@yanibianchi_), y la pregunta es la que ella hace en sus sesiones.', [
  ver('A', 'ejercicio', 'Hacelo conmigo', [
    L('0:00', 'V', 'Hacé esto conmigo. Te lleva un minuto.', 'Arranque'),
    L('0:03', 'V', 'Pensá en algo que te pasa siempre igual. La misma discusión, la misma reacción.'),
    L('0:09', 'V', 'Ahora buscá la primera vez que sentiste exactamente eso. No la busques mucho. Lo primero que aparezca.'),
    L('0:16', 'B', 'Silencio de dos segundos. Ella con los ojos cerrados.'),
    L('0:18', 'V', 'Y ahora la pregunta que hago en las sesiones: ¿qué necesitabas en ese momento?', 'Es su pregunta, del video del 09-12 · en pantalla: ¿QUÉ NECESITABAS EN ESE MOMENTO?'),
    L('0:24', 'V', 'Dejame en los comentarios la palabra que te salió.')],
    'Si querés mirarla conmigo, escribime PAZ.',
    ['Hacé esto conmigo. Te lleva un minuto.', 'Te hago la pregunta que hago en las sesiones.',
     'Pensá en algo que te pasa siempre igual.'],
    ['Si querés mirarla conmigo, escribime PAZ.', 'Dejame la palabra que te salió. Te leo.']),
  ver('B', 'hoja', 'No escribas lo que sentís', [
    L('0:00', 'O', 'No escribas lo que sentís. Eso te alivia un rato y no te muestra nada.', 'Arranque · cenital, ya escribiendo'),
    L('0:05', 'O', 'Escribí la última vez que te pasó. Dónde estabas, quién estaba, qué te dijeron.'),
    L('0:12', 'O', 'Abajo, una sola pregunta: ¿cuándo fue la primera vez que sentí esto?'),
    L('0:17', 'O', 'Y debajo: ¿qué necesitabas en ese momento?', 'En la hoja se lee la pregunta'),
    L('0:21', 'V', 'Lo que aparece no te lo traigo yo. Ya lo traías vos.', 'Ella a cámara, recién acá')],
    'Dejame la palabra que te salió. Y si querés mirarla conmigo, escribime PAZ.',
    ['No escribas lo que sentís. Eso no te muestra nada.', 'Agarrá una hoja. Esto se hace escribiendo.'],
    meta='Duración ≈25 s'),
  ver('C', 'off', 'Animate a escucharte', [
    L('0:00', 'O', 'Cerrá los ojos un segundo.', 'Arranque · imagen: la ventana con luz'),
    L('0:03', 'O', 'Pensá en lo último que te hizo sentir chiquita.', 'Imagen: sus manos con el mate'),
    L('0:08', 'O', 'Ahora preguntate: ¿qué necesitabas en ese momento?'),
    L('0:13', 'O', 'No lo que hiciste. Lo que necesitabas.', 'En pantalla: LO QUE NECESITABAS'),
    L('0:17', 'O', 'Animate a escucharte. Ahí empieza todo.')],
    'Contame la palabra en comentarios. Y si querés seguir, escribime PAZ.',
    ['Cerrá los ojos un segundo.', 'No lo que hiciste. Lo que necesitabas.'],
    meta='Duración ≈20 s'),
]))

# ── B-05 · Cuerpo y movimiento ───────────────────────────────────────────────────────────────────
T.append(tema('B-05', 'Entrenás y hay algo que no cambia', 'para gente nueva', 'A',
  'las colabs con @fer.porta.coach son lo mejor de toda la cuenta (4.391, 2.474 y 2.285 vistas), y ella ya es corredora.', [
  ver('A', 'colab', 'Con el entrenador', [
    L('0:00', 'T', 'Entrenás, entrenás, y hay algo que no cambia. ¿Por qué, Betii?', 'Arranque · los dos en cuadro'),
    L('0:04', 'V', 'Desde mi mirada, el inconsciente busca seguridad. Cuando no ve resultados, se bloquea.'),
    L('0:10', 'V', 'El cuerpo frena para protegerse.'),
    L('0:13', 'T', '¿Y qué hacés con eso?'),
    L('0:15', 'V', 'Cambiar también los hábitos internos. No hablarte mal. No decirte todos los días «qué fea estoy, no voy a poder».'),
    L('0:22', 'V', 'Mente y cuerpo van juntos. Si no, no hay cambio de verdad.')],
    'Si te pasa, escribime PAZ.',
    ['Entrenás, entrenás, y hay algo que no cambia.', '¿Por qué sabemos que entrenar nos hace bien y no lo hacemos?'],
    meta='Duración ≈28 s · ' + AV + ': que el entrenador quiera'),
  ver('B', 'corriendo', 'Mientras recupero el aire', [
    L('0:00', 'V', 'Recién termino de correr y te quiero decir algo.', 'Arranque · agitada, caminando'),
    L('0:03', 'V', 'Podés ir a entrenar, ponerte un lindo outfit, ir todos los días.'),
    L('0:07', 'V', 'Pero si mientras tanto te decís «qué fea estoy, no voy a poder», el cuerpo frena.'),
    L('0:13', 'V', 'Desde mi mirada, el cuerpo se protege. La emoción se libera cuando uno está en movimiento.'),
    L('0:19', 'V', 'Hoy probá cambiar una sola frase. La que te decís frente al espejo.')],
    'Si te resuena, escribime PAZ.',
    ['Recién termino de correr y te quiero decir algo.', 'Podés ir a entrenar todos los días y que nada cambie.'],
    meta='Duración ≈24 s'),
  ver('C', 'dosCapas', 'Lo que te decís frente al espejo', [
    L('0:00', 'V', 'Vamos, hoy sí.', 'Arranque · atándose las zapatillas · en pantalla: «no voy a poder»'),
    L('0:03', 'V', 'Uf, qué lindo día.', 'En pantalla: «qué fea estoy»'),
    L('0:05', 'V', 'Arranco el lunes.', 'En pantalla: «para qué, si siempre abandono»'),
    L('0:07', 'B', 'Corte. Ella a cámara, seria.'),
    L('0:08', 'V', 'Lo que te decís por dentro también entrena. Son hábitos internos.'),
    L('0:13', 'V', 'Y el cuerpo escucha. Frena para protegerse.')],
    'Si te pasa, escribime PAZ.',
    ['Lo que decís / lo que te decís por dentro.', 'Vamos, hoy sí. (Y por dentro: no voy a poder.)'],
    meta='Duración ≈18 s'),
]))

# ── B-06 · Elegirse ───────────────────────────────────────────────────────────────────────────────
T.append(tema('B-06', 'Aprendí a elegirme', 'para que la conozcan', 'A',
  'es la frase central de su reel del 27-02 y cierra el círculo de la presentación: de «no había lugar para mí» a «me elijo».', [
  ver('A', 'eleccion', 'Qué incómoda es una mujer que se elige', [
    L('0:00', 'V', 'Qué incómoda puede resultar una mujer cuando empieza a elegirse.', 'Arranque'),
    L('0:04', 'V', 'Cuando dice que no. Cuando dice qué quiere. Cuando pone un límite.'),
    L('0:09', 'V', 'Yo lo viví. Durante años no sabía dónde estaba lo que me gustaba.'),
    L('0:14', 'V', 'Aprendí a elegirme, a poner límites, a cuidarme. Porque sé muy bien lo que vale.'),
    L('0:20', 'V', 'Y sí: a algunos les molesta. Es parte.'),
    L('0:23', 'V', 'Elegirte no es egoísmo. Es dejar de sobrevivir.')],
    PAZ,
    ['Qué incómoda puede resultar una mujer cuando empieza a elegirse.', 'Elegirte no es egoísmo.',
     'El día que puse el primer límite, alguien se enojó.'],
    meta='Duración ≈27 s'),
  ver('B', 'historia', 'El primer límite', [
    L('0:00', 'V', 'El primer límite que puse, alguien se enojó.', 'Arranque · ' + AV + ': que tenga un recuerdo así'),
    L('0:04', 'V', 'Y por un momento pensé que había hecho algo mal.'),
    L('0:08', 'V', 'Yo había sido siempre la que se ocupaba de todos. Decir que no era nuevo.'),
    L('0:13', 'V', 'Con el tiempo entendí que no me estaba eligiendo. Y que poner un límite también es cuidarme.'),
    L('0:20', 'V', 'Hoy acompaño a mujeres en ese mismo paso: mirarse y elegirse cada día.')],
    PAZ,
    ['El primer límite que puse, alguien se enojó.', 'Decir que no me costó años.'],
    meta='Duración ≈25 s'),
  ver('C', 'cocinando', 'Hoy cociné lo que yo quería', [
    L('0:00', 'V', 'Hoy cociné lo que yo tenía ganas. Y parece una boludez.', 'Arranque · cocinando'),
    L('0:04', 'V', 'Durante años cociné lo que querían los demás. Y si me preguntaban, «me da igual».'),
    L('0:10', 'V', 'No era que me diera igual. No sabía qué quería.'),
    L('0:14', 'V', 'Elegirte empieza por cosas así de chiquitas.'),
    L('0:17', 'V', 'Hoy probá: elegí una cosa antes de saber qué quieren los demás.')],
    PAZ,
    ['Hoy cociné lo que yo tenía ganas. Y parece una boludez.', '«¿Qué cocinamos?» «Me da igual.» Durante años.'],
    meta='Duración ≈22 s'),
]))

# ── Más arranques por tema, con sus palabras (se suman a los de cada versión, sin repetir) ──────────
MAS = {
 'B-01': ['No había lugar para mí. Y tardé años en darme cuenta.', 'Me ocupaba de todos. De mí, nunca.',
          'Durante años no supe qué me gustaba. Ni qué quería.', 'Le decía a todos que estaba bien. Y vivía en supervivencia.',
          'Soy docente, soy mamá, y durante mucho tiempo no me estaba eligiendo.', 'Te cuento cómo llegué a esto. No fue por casualidad.',
          'Si algo de mi historia te resuena, quedate.', 'Hice la formación hace años. Este año sentí que tenía que mostrarme.'],
 'B-02': ['¿Qué pasa en una sesión? Te lo cuento en veinte segundos.', 'No te voy a decir qué te pasa. Te voy a preguntar.',
          'Si te da vergüenza escribirme porque no sabés cómo es, esto es para vos.', 'Una sesión no es lo que te imaginás.',
          'Lo primero que te pregunto cuando llegás es esto.', 'Nunca hiciste y no te animás a preguntar. Te cuento.'],
 'B-03': ['«Tranqui, yo me ocupo.» ¿Y quién se ocupa de vos?', 'Si sos la que se ocupa de todos y de todo, frená un segundo.',
          'Hacerlo sola no es ser fuerte. A veces es no saber pedir.', '«No me molesta.» Sí te molesta.',
          '¿Cuándo fue la última vez que alguien hizo algo por vos sin que lo pidas?', 'Dejá de sobrevivir. Empezá por una frase.'],
 'B-04': ['Te hago una pregunta y contestala en voz baja.', 'Esto que vas a hacer ahora lo hago en las sesiones.',
          '¿Qué necesitabas en ese momento? Pensalo antes de seguir.', 'Un minuto. Una pregunta. Y una palabra.',
          'Lo que aparece no te lo traigo yo. Ya lo traías vos.', 'Animate a escucharte. Te muestro cómo.'],
 'B-05': ['El cuerpo frena para protegerse. Y el tuyo te está avisando algo.', 'No es falta de voluntad.',
          'Mente y cuerpo van juntos. Si uno no quiere, el otro no avanza.', 'Ir al gimnasio todos los días y hablarte mal todos los días.',
          '«Qué fea estoy.» Eso también lo entrenás.', 'La emoción se libera cuando uno está en movimiento.'],
 'B-06': ['Elegirme me costó años. Y a algunos les molestó.', 'Poner un límite también es cuidarte.',
          'No sabía qué quería. Ahora lo sé, y no pido perdón.', 'Me elijo cada día. Y no es egoísmo.',
          'Hay mujeres que nunca se preguntaron qué quieren. Yo era una.', 'El día que dije que no, nadie se murió.'],
}
for t in T:
    for X in [t] + t['versiones']:
        X['hooks'] = X['hooks'] + [h for h in MAS[t['r']] if h not in X['hooks']]

# ── Fila de ideas nuevas: cada una con el reel que la inspiró ──────────────────────────────────────
IDEAS = {'n': 7, 'titulo': 'Ideas para lo que sigue', 'resumen': 'Si te gusta alguna, tocá «Lo haría» y la guionamos',
         'labels': ['Cómo es', 'Cómo lo harías vos', 'Qué pide'], 'items': [
  {'id': 'Dc1v5rRuYyV', 'formato': '«Me da igual»', 'cuenta': '@pame.sanar', 'datos': '202 mil vistas · su normal ronda las 2 mil',
   'tags': ['selfie', 'una toma', 'frase que decimos'],
   'mecanica': ['Arranca con una frase que todas decimos sin pensar.', 'La da vuelta: «a veces la decimos tantas veces que termina siendo verdad».', 'Cierra con un experimento chiquito para hoy.'],
   'ideas': ['«Me da igual.» Durante años no supe qué me gustaba.', 'Hoy elegí una cosa antes de saber qué quieren los demás.'],
   'pide': 'Nada: celular y casa.'},
  {'id': 'Dgime9sBpWF', 'formato': '«Mejor otro día»', 'cuenta': '@carladiazdesanacion', 'datos': 'Biodescodificación, cuenta del tamaño de la tuya',
   'tags': ['frase que decimos', 'miedo'],
   'mecanica': ['La frase con la que postergamos lo que sí queríamos hacer.', 'Cuenta que no es pereza: es miedo decidiendo por vos.'],
   'ideas': ['«Mejor otro día.» ¿Cuántas veces lo dijiste teniendo ganas?', 'El miedo no tiene que decidir por vos.'],
   'pide': 'Nada: celular y casa.'},
  {'id': 'DgzwFfhhVYF', 'formato': 'Lo que se achicó tu vida', 'cuenta': '@carladiazdesanacion', 'datos': 'Biodescodificación',
   'tags': ['reflexión', 'cosas cotidianas'],
   'mecanica': ['No habla de grandes cosas: habla de lo cotidiano que dejaste de hacer.', 'Te das cuenta de cuánto se achicó tu vida cuando pensás en lo que extrañás.'],
   'ideas': ['¿Qué dejaste de hacer cuando empezaste a ocuparte de todos?', 'Yo dejé de correr por mí. Volví a hacerlo por mí.'],
   'pide': 'Si querés, imágenes tuyas corriendo o con el mate.'},
  {'id': 'DgyLUSup_Mi', 'formato': '«La que sos, no la que esperaban»', 'cuenta': '@yanibianchi_', 'datos': '42 mil vistas',
   'tags': ['frase corta', 'identidad'],
   'mecanica': ['Una sola frase fuerte, dicha a cámara.', 'Le habla a la mujer que vivió para cumplir lo que esperaban de ella.'],
   'ideas': ['Ser la hija, la mamá, la docente que esperaban. ¿Y vos?', 'Aprendí a ser la que soy, no la que esperaban.'],
   'pide': 'Nada: una toma.'},
  {'id': 'DUjS2KTEpxa', 'formato': 'Volver con el entrenador', 'cuenta': 'Tu colab con @fer.porta.coach', 'datos': '4.391 vistas · tu mejor video',
   'tags': ['colab', 'cuerpo y emoción'],
   'mecanica': ['Él pregunta lo que su gente se pregunta; vos contestás desde tu mirada.', 'Le llega a gente que no te conoce: la de él.'],
   'ideas': ['«¿Por qué empiezo a entrenar y abandono?»', '«¿Qué cambia primero, la cabeza o el cuerpo?»'],
   'pide': 'Que él quiera grabar otra vez (o otro entrenador, nutricionista o profe de yoga).'},
  {'id': 'Dd9Fbh0xEQD', 'formato': 'El mate de los martes (serie)', 'cuenta': 'Formato de @pame.sanar', 'datos': '147 mil vistas en la de referencia',
   'tags': ['serie', 'siempre igual'],
   'mecanica': ['Mismo lugar, mismo mate, misma hora todas las semanas.', 'Una duda real que te llegó por WhatsApp, sin nombre, contestada en treinta segundos.'],
   'ideas': ['«Me escribieron esto esta semana:» y la pregunta en pantalla.', 'La gente empieza a esperar el martes.'],
   'pide': 'Preguntas reales que te lleguen (sin datos de quién las mandó).'},
 ]}

# ── Hechos: sus videos que ya funcionaron, para tenerlos a mano ────────────────────────────────────
def hecho(r, tipo, titulo, ej, meta, lineas, cierre='Si algo de esto te resuena, te espero.'):
    return {'r': r, 'tipo': tipo, 'titulo': titulo, 'meta': meta, 'ej': ej, 'ejde': 'El video publicado', 'nota': '',
            'lineas': lineas, 'cierre': cierre, 'hooks': [], 'cierres': [], 'hookIdx': 0, 'versiones': [], 'recomendacion': ''}
H = [
  hecho('H-01', 'Colab · con @fer.porta.coach', 'Entrenás y hay algo que no cambia', 'DUjS2KTEpxa', 'Publicado el 09-02 · 4.391 vistas · el mejor de la cuenta', [
    L('0:00', 'T', '¿Por qué alguien que entrena con frecuencia no cambia?'),
    L('0:06', 'V', 'Desde mi mirada, el inconsciente busca seguridad. Cuando no ve resultados, se bloquea.'),
    L('0:15', 'V', 'La biología frena para protegerse.'),
    L('0:30', 'V', 'Tenés que cambiar también ciertos hábitos internos. No hablarte mal.')], 'Sin pedido al final: termina en la charla.'),
  hecho('H-02', 'Su historia a cámara', 'Fui la mujer que se ocupaba de todos', 'DVRpJ3bkhQd', 'Publicado el 27-02 · 40 me gusta', [
    L('0:00', 'V', 'Durante muchos años fui la mujer que se ocupaba de todos y de todo.'),
    L('0:06', 'V', 'Con el tiempo me di cuenta de que vivía en un lugar de supervivencia.'),
    L('0:18', 'V', 'No había lugar para mí.'),
    L('0:39', 'V', 'Aprendí a elegirme, a poner límites, a saber qué es lo que quiero.'),
    L('1:03', 'V', 'Si te resuena, te espero.')], 'Si te resuena, te espero.'),
  hecho('H-03', 'Presentación · mientras cocina', 'Soy Betiana', 'DWCmEnFjhkY', 'Publicado el 18-03 · 1.542 vistas · fijado', [
    L('0:00', 'V', 'Hoy mientras estaba cocinando me dieron ganas de hacerles un video para contarles un poco sobre mí.'),
    L('0:15', 'V', 'Soy biodescodificadora. También hago sesiones de reiki.'),
    L('0:36', 'V', 'Soy docente de primaria. Me encanta mi profesión. Soy mamá de tres hijas maravillosas.'),
    L('1:05', 'V', 'Si algo de todo esto te resuena, te espero.')], 'Si algo de todo esto te resuena, te espero.'),
]

POR_TEMA = {t['r']: t for t in T}
ORDEN = ['B-01', 'B-02', 'B-03', 'B-04', 'B-05', 'B-06']
PORQUE = {
  'B-01': 'Primera. Se fija arriba del perfil y reemplaza a la presentación de marzo.',
  'B-02': 'Segunda. Quien llega por la presentación tiene al lado cómo es una sesión.',
  'B-03': 'Tercera. La primera para gente que no la conoce.',
  'B-04': 'Cuarta. Para que la gente comente y le escriba.',
  'B-05': 'Quinta. Si el entrenador acepta, va la A; si no, la B (sola, corriendo).',
  'B-06': 'Sexta. Cierra el mes con su historia, del otro lado.',
}

D = {
  'titulo': 'Los primeros seis, con tus palabras.',
  'intro': [
    'Seis videos, uno por semana. Cada uno tiene tres formas de grabarlo: A, B y C. Elegí la que te salga más natural.',
    'Las frases salen de lo que vos ya dijiste en tus videos: «la mujer que se ocupaba de todos y de todo», «no había lugar para mí», «aprendí a elegirme», «no vengo a decirte qué es lo que te pasa», «¿qué necesitabas en ese momento?».',
    'Más abajo, «Hechos»: tus videos que ya funcionaron, con sus números, para tenerlos de modelo. Y al final, ideas para lo que sigue, cada una con su video.',
    'Cada guion tiene a la derecha el video que lo inspiró. Todos siguen el mismo orden: arranque, lo que pasa, por qué pasa, qué hacer y el cierre.',
    'Todos los textos se pueden cambiar: tocá cualquier frase y escribí encima. Se guarda solo. Abajo de cada guion hay otros arranques y cierres para elegir.',
    'Lo marcado «A validar» es algo que solo vos sabés. Ninguno promete curar nada ni lleva cifras.',
  ],
  'reglas': [
    'Un video por semana.',
    'Todos cierran igual: «escribime PAZ». Así sabemos qué video trajo cada mensaje.',
    'Siempre vos: tu cara, tu casa, tu mate. Nada de imágenes de banco ni hechas con IA.',
    'Cuando un video se graba, tocá «Marcar hecho» y pasa a la fila «Hechos».',
  ],
  'refs': [],
  'tanda': {'titulo': 'Para grabar ahora', 'resumen': 'El orden sugerido, uno por semana, con su referencia al lado',
            'items': [POR_TEMA[r] for r in ORDEN] + H, 'variaciones': []},
  'jornada': {'orden': ORDEN, 'porque': PORQUE},
  'hechos': [h['r'] for h in H],
  'ideas': IDEAS,
}
src = ('/* Guiones de diciembre 2026 · Betii Villanueva. Lo genera armar-tablero.py: no editar a mano.\n'
       '   Fuente: vault-obsidian-git/clientes/betii-villanueva/REELS-2026-12.md. */\nwindow.GUIONES = ' + json.dumps(D, ensure_ascii=False, indent=1) + ';\n')
open('guiones.js', 'w', encoding='utf8').write(src)
print('ok', len(T), 'temas,', sum(1 + len(t['versiones']) for t in T), 'versiones')
