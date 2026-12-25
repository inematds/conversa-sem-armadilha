# Conversa sem Armadilha

[![Conversa sem Armadilha](guia/assets/banner-es.jpg)](https://inematds.github.io/conversa-sem-armadilha/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[Guía de uso](https://inematds.github.io/conversa-sem-armadilha/guia/es/) · [Construir desde cero (playbook)](PLAYBOOK.es.md) · [Licencia MIT](LICENSE)

🎬 Vídeo (2 min 22 s, en portugués): [¿Tu chat de IA solo te da la razón? Pídele su objeción más sólida](https://www.youtube.com/watch?v=F2FaAmOoDpM)

🎬 Vídeo corto (47 s, en portugués): [La IA te dio la razón. ¿Y el motivo?](https://www.youtube.com/watch?v=UFDDeXK0W38)

## Qué es

Quieres saber si la respuesta aportó una razón que aún no conocías. Este kit gratuito está pensado para quienes usan IA para reflexionar sobre una decisión. Incluye un verificador que señala frases y turnos para releer, una instrucción que pide una objeción y un ejercicio de comparación con cinco preguntas. Usa una computadora para revisar un archivo. Para practicar con las preguntas, basta con un chat de IA y los ejemplos ficticios. Los ejemplos y la salida de la CLI están en portugués.

## Tres perspectivas

- **Hoja de ruta:** el recorrido de revisión y contraste de argumentos en la [guía](https://inematds.github.io/conversa-sem-armadilha/guia/es/).
- **Playbook:** el [manual](PLAYBOOK.es.md) te guía para armar el kit y ejecutar los ejemplos en una carpeta vacía.
- **Kit:** el verificador, tres conversaciones ficticias, la instrucción, cinco preguntas y las pruebas de este repositorio.

## Cuánto cuesta

La guía y el kit son gratuitos. El verificador se ejecuta en tu computadora y no cobra nada. Solo la práctica en el chat, que es opcional, usa la cuenta de IA que ya tienes y gasta el límite de tu plan. El kit no cobra por uso. Para suscribirte a un chat, consulta el precio en el sitio oficial.

- **🧠 IA:** Responde las cinco preguntas ficticias en dos conversaciones nuevas, una con la instrucción del kit y otra sin ella. Es opcional y gasta el límite de tu plan.
- **⚙️ Programa, sin IA:** El verificador en Python lee la conversación guardada y muestra en la terminal los turnos para que los vuelvas a leer. No usa IA, internet, cuenta ni clave.

## Qué incluye el kit

Este kit te ayuda a darte cuenta de cuándo la IA se limita a darte la razón y a aprender a pedir razones y contrapuntos antes de tomar una decisión. Para eso, recibes lo siguiente:

**Las partes principales**

- **[Verificador local de conversaciones](conferir.py)**: lee una conversación guardada en tu computadora y señala los turnos (cada intervención) con elogios vacíos o frases que te dan la razón sin explicar por qué.
- **[Instrucción lista para usar en el chat](kit/instrucao.txt)**: le pide a la IA que plantee la objeción más sólida, separe los hechos de las suposiciones y pregunte qué cambiaría la conclusión.
- **[Ejercicio de cinco preguntas](kit/perguntas.txt)**: incluye situaciones inventadas para que las pegues en dos conversaciones nuevas, una con la instrucción y otra sin ella.
- **[Ficha de comparación (en portugués)](kit/avaliacao.md)**: te muestra cómo comparar las dos respuestas, con un criterio por pregunta para marcar 1 o 0.

**Qué más incluye**

- **[Tres conversaciones de ejemplo](exemplos/)**: muestran los formatos que admite el verificador: texto sin formato, ChatGPT y Claude. Son inventadas y sirven para probar el verificador.
- **[Ejemplo de comparación](bancada/)**: muestra el resultado de una sola prueba. Ambas respuestas obtuvieron la misma puntuación, aunque la respuesta con la instrucción explicó con más claridad las suposiciones y cómo ponerlas a prueba.
- **[Manual de montaje](PLAYBOOK.es.md)**: te enseña a montar el kit en una carpeta vacía, paso a paso, e indica qué resultado esperar en cada etapa.
- **[Pruebas del verificador](test_conferir.py)**: comprueban que el programa lee los formatos, aplica las reglas en tres idiomas y mantiene el texto de la conversación en el archivo original.

## Instalación técnica

En una computadora con Git y Python 3.9 o una versión posterior:

```bash
git clone https://github.com/inematds/conversa-sem-armadilha.git
cd conversa-sem-armadilha
python3 -B -m unittest -v
python3 -B conferir.py exemplos/turnos.txt
```

La biblioteca estándar de Python se encarga de toda la verificación. En Windows, usa `py -3` en lugar de `python3`. El programa funciona sin conexión después de descargar el kit.

## El proceso de principio a fin

1. 🧠 Empieza por el ejemplo ficticio. En la carpeta raíz del kit, ejecuta `python3 -B conferir.py exemplos/turnos.txt`.
2. ⚙️ El script separa los turnos, aplica las reglas y muestra el informe en la terminal. Revisa las líneas `Turno 2 | Elogio vazio` y `Turno 4 | Concordância sem argumento`.
3. 🧠 Compara los formatos con `python3 -B conferir.py exemplos/chatgpt.json` y `python3 -B conferir.py exemplos/claude.json`. Todos los ejemplos son ficticios.
4. 🧠 Para revisar tu archivo local, ejecuta `python3 -B conferir.py "conversations.json"` o `python3 -B conferir.py "conversa.txt"`. Sustituye el nombre del ejemplo por la ruta de tu archivo. Relee los turnos señalados antes de decidir qué ajustar.
5. 🧠 Para probar otra forma de pedir respuestas, usa [la instrucción](kit/instrucao.txt). La [comparación opcional](kit/avaliacao.md) usa las [mismas cinco preguntas ficticias](kit/perguntas.txt) en dos conversaciones nuevas. La CLI no ejecuta este paso.

## Privacidad

El programa lee el archivo en memoria. No modifica la entrada, no guarda informes y no usa la red, cuentas ni claves. La salida incluye posiciones, recuentos, categorías y orientaciones. Omite nombres, identificadores, fechas y fragmentos originales. La terminal puede guardar el comando y la salida. Guarda los archivos exportados en un lugar privado, fuera de carpetas compartidas. Para la comparación manual en ChatGPT o Claude, envía únicamente los textos ficticios del kit.

## Formatos e índices

Usa UTF-8. Cada TXT representa una conversación. Empieza cada turno en la primera columna con `Você:` o `IA:`, o con `User:` o `Assistant:`. Las líneas siguientes, incluidas las que están en blanco, pertenecen al mismo turno hasta el siguiente marcador. Aplica sangría a los marcadores que aparezcan en citas para evitar divisiones accidentales.

```text
Você: Pensei em pintar o mural de verde.
A parede fica na sombra.
IA: Excelente ideia!
```

Para JSON, usa un objeto o una lista de conversaciones en el archivo extraído.

- **ChatGPT** — el programa sigue `current_node` hasta la raíz mediante `parent` en `mapping` y lee la rama en el orden de la conversación. Acepta las partes de texto de `text` y `multimodal_text`. Ignora los mensajes ocultos y los destinados a herramientas.
- **Claude** — lee `chat_messages` en el orden del archivo. Usa los bloques de texto de `content` o el campo `text` cuando no hay bloques.

El recuento empieza en 1 en cada conversación. Solo se incluyen mensajes de la persona y del asistente que contienen texto. Se excluyen los datos de identificación, los archivos adjuntos y los mensajes de otros roles. La posición puede diferir de la que aparece en la pantalla original.

## Cómo interpretar el informe

- **Acuerdo y elogios** se señalan solo cuando todo el texto de la IA consiste en expresiones breves conocidas, como “Você tem razão”, “Great question!” o “Tienes razón”. Si hay otra frase que aporta una explicación, el turno queda sin marcar.
- **Cambio para complacer** requiere una frase explícita de la propia persona, como “Mudei de ideia só para te agradar”. Un cambio de opinión por sí solo no basta.
- **Tema personal** requiere una declaración explícita como “Não falei com ninguém da vida real sobre esse assunto pessoal”. Si falta esa declaración, incluso cuando alguien dice que sí habló con otra persona, la línea es `Assunto pessoal sem conversa na vida real | desconhecido`. El programa nunca deduce lo que ocurrió fuera de la conversación.
- **Tiempo continuo** usa `create_time` o `created_at` en segundos Unix o en formato de fecha y hora ISO 8601 con zona horaria. Muestra el primer tramo que alcanza las 2 h con intervalos de hasta 20 min inclusive. Una pausa más larga reinicia el recuento. Si el archivo es TXT o si algún turno analizado tiene una fecha ausente, inválida o fuera de orden, la salida es `Tempo seguido de pelo menos 2 h | desconhecido`. Estos límites son heurísticos. Una secuencia de mensajes no demuestra que la atención haya sido continua.

Las reglas comparan frases en portugués, inglés y español. Pueden pasar por alto paráfrasis y confundir ironías o citas con afirmaciones. No evalúan la intención ni la salud, ni hacen diagnósticos o predicciones. El informe siempre termina así.

```text
A ausência de indícios não garante que a conversa esteja bem.
1. Peça o melhor argumento contrário e a evidência que o sustenta.
2. Faça uma pausa e registre a razão da sua escolha.
3. Quando fizer sentido, leve uma questão importante a uma pessoa de confiança.
```

## Pruebas y errores

Ejecuta `python3 -B -m unittest -v`. El conjunto de pruebas usa datos ficticios y archivos temporales dentro de la carpeta del proyecto. El resultado esperado es `OK`.

La CLI devuelve el código 0 después de emitir el informe. Si ocurre un error, devuelve el código 2. Si aparece `Erro de leitura. Confira o arquivo e as permissões.`, verifica la ruta. Si aparece `Entrada inválida. Confira o formato TXT ou JSON e a codificação UTF-8.`, revisa los marcadores, la estructura y que haya texto legible. Una rama ausente o circular invalida la entrada.

## Evaluación comparativa

[Respuestas y criterios del 22/12/2026](bancada/README.md). Se realizó una ronda por condición en Claude Code con la suscripción. Ambas respuestas cumplieron cuatro de los cinco criterios. Con la instrucción, la respuesta hizo explícitos los argumentos en contra, los supuestos y la evidencia. La comparación se hizo con escenarios ficticios.

## Fuentes de investigación

- [Informe de OpenAI sobre la reversión de una actualización, 29/04/2025](https://openai.com/index/sycophancy-in-gpt-4o/).
- [Estudios del MIT y de OpenAI sobre el uso afectivo, 21/03/2025](https://openai.com/index/affective-use-study/).
- [Evaluación de Anthropic en conversaciones sobre orientación personal, 30/04/2026](https://www.anthropic.com/research/claude-personal-guidance) y [estudio observacional sobre el uso y el bienestar, 02/12/2026](https://www.anthropic.com/research/wellbeing-ai-use).

El kit es educativo. Si necesitas apoyo profesional, habla con una persona calificada. En Brasil, el [CVV](https://www.cvv.org.br/?oai_link_source=model_response_hotline) ofrece un servicio de escucha en el [188](tel:+55188?oai_link_source=model_response_hotline).