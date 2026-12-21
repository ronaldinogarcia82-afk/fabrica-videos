# GUION — ¿Nochevieja? No digas "Old Night", di New Year's Eve

**Nicho:** ingles · **Modelo:** `modelos/ingles/no-digas-di.md` · **Video #7 de "Para hoy" (2026-12-21)** · **Escenas:** 21 · **Palabras de voz:** 185
**Voz:** es-US-AlonsoNeural (Alonso), -5 % · **Música:** retro · **Sonidos:** 8bit · **Duración estimada:** ~85–95 s de voz + CTA 3 s (sin render: la mide el animador)

## Por qué la gente se queda
1. **Frase mala en grande al segundo 0** ("OLD NIGHT" + ❌), como pide el modelo.
2. **Bucle abierto:** "la última la vas a gritar a medianoche" → cuenta regresiva 10→1 en inglés y HAPPY NEW YEAR! con `impacto`.
3. **Cuatro bloques NO/SÍ** con `comparar` (inglés correcto en tarjeta, pronunciación en la voz).
4. **Útil para el 31:** brindis (Cheers!), despedida (See you next year!) y la cuenta regresiva: se guarda.
5. **Quiz final A/B** sin porcentajes.

## Notas para el animador
- Pronunciación (voz en español; en pantalla inglés correcto): New Year's Eve = Niú Yírs Iiv · Christmas Eve = Crísmas Iiv · Health = Jelz · Cheers = Chíirs · See you next year = Sí iu next yíir · the = de · Happy New Year = Jápi Niú Yíir · ten, náin, éit, séven, six, fáiv, for, zrii, tu, uan.
- Escuchar en `voz.wav` que Alonso no lea "six" como "seis" ni "for" raro; si pasa, escribir "sics" en la voz.
- "Health!" solo no es un brindis en inglés; "To your health!" sí existe (más formal). Por eso la voz dice "no digas solo Jelz".
- Los contadores de las escenas 14–15 bajan (10→6 y 5→1); si el motor no cuenta hacia abajo, cambiar por `titulo` con los números. Animador: contadores sincronizados con la voz (`en`, `dur` largo y límites ±0.49 para que cada número caiga al decirlo; un solo `tick`).
- Encuesta de la escena 18 con `revelar: 60` (no muestra porcentajes).

## Escena por escena
| # | VOZ (= subtítulo) | QUÉ SE VE (y ≥ 36) | POR QUÉ FUNCIONA |
|---|---|---|---|
| 1 | Si para decir Nochevieja dices Old Náit… no lo digas más. | titulo "OLD NIGHT"; emoji ❌ · impacto | Gancho: el error en grande, impacto. |
| 2 | Hoy, cuatro frases para tu treinta y uno en inglés. | contador 1→4 "FRASES PARA EL 31" | Promesa numerada. |
| 3 | Quédate: la última la vas a gritar a medianoche. | titulo "FRASE #4"; emoji 🕛 | Bucle abierto: la #4 llega con la cuenta regresiva. |
| 4 | Uno: no digas Old Náit. Di Niú Yírs Iiv. | comparar NO ❌ (🌙 Old Night) vs SÍ ✅ (🎉 New Year's Eve) | Error 1: NO/SÍ con la palabra correcta. |
| 5 | Iiv es la víspera: la noche antes de una fiesta. | titulo "EVE = VÍSPERA"; emoji 🌙 | Por qué: eve = víspera. |
| 6 | Por eso el veinticuatro de diciembre es Crísmas Iiv. | sello "24 DIC / CHRISTMAS EVE" | Ejemplo con otra fecha que ya conocen (solo como ejemplo de la palabra). |
| 7 | Dos: al brindar, no digas solo Jelz. Di Chíirs. | comparar NO ❌ (🩺 Health!) vs SÍ ✅ (🥂 Cheers!) | Error 2: traducir "salud". |
| 8 | Jelz es salud de médico. Chíirs, la del brindis. | titulo "CHEERS! = ¡SALUD!"; emoji 🥂 | Diferencia clara, fácil de recordar. |
| 9 | Si alguna vez brindaste traduciendo, comenta YO. | comenta "YO" | Interacción 1: identificación. |
| 10 | Tres: al despedirte, no digas Sí iu de next yíir. | comparar NO ❌ (👋 See you the next year) vs SÍ ✅ (😄 See you next year!) | Error 3: el "the" que sobra. |
| 11 | Sin de. Next yíir, solito, ya es el año que viene. | titulo "SIN "THE""; titulo "NEXT YEAR = EL AÑO QUE VIENE" | Regla en una línea. |
| 12 | La broma clásica del treinta y uno: nos vemos… en otro año. | emoji 😄; titulo "BROMA DEL 31" | Humor: la broma típica del 31. |
| 13 | Y la cuatro… es la que vas a gritar a medianoche. | emoji 🕛 · subida | Falso final con `subida`. |
| 14 | Cuenta en inglés: ten, náin, éit, séven, six. | titulo "COUNTDOWN"; contador 10→6 "TEN · NINE · EIGHT…" | Cuenta regresiva parte 1 (participación: la dicen en voz alta). |
| 15 | Fáiv, for, zrii, tu, uan… | contador 5→1 "FIVE · FOUR · THREE…" | Cuenta regresiva parte 2. |
| 16 | ¡Jápi Niú Yíir! | titulo "HAPPY NEW YEAR!"; emoji 🎆 · impacto | Clímax con `impacto` y chispas. |
| 17 | Repaso: Niú Yírs Iiv, Chíirs, Sí iu next yíir y Jápi Niú Yíir. | lista: New Year's Eve = Nochevieja · Cheers! = ¡Salud! · See you next year! · Happy New Year! | Repaso = guardados. |
| 18 | Quiz: a medianoche, ¿qué gritas? | encuesta "Medianoche del 31" A: Happy New Year's Eve! / B: Happy New Year! (sin porcentajes) | Quiz A/B sin porcentajes. |
| 19 | ¿A: Jápi Niú Yírs Iiv, o B: Jápi Niú Yíir? | comparar A (🌙 Happy New Year's Eve!) vs B (🎆 Happy New Year!) | Las dos opciones dichas en voz. |
| 20 | Este treinta y uno, brinda en inglés. | titulo "ESTE 31"; titulo "BRINDA EN INGLÉS" | Frase citable. |
| 21 | ¿Tú cuál gritarías? Comenta A o B. | comenta "A o B" | Interacción final: Comenta A o B. |

**CTA final:** "Guárdalo" — para brindar en inglés el 31 (3 s)

## Base de los datos
- New Year's Eve = 31 de diciembre, sobre todo la noche (Oxford Learner's Dictionaries; Britannica Dictionary; Dictionary.com: eve = la noche/el día antes de una fiesta).
- Christmas Eve = 24 de diciembre (mismo uso de eve).
- Cheers = brindis en inglés; "salud" significa health, pero como brindis se traduce cheers (Wiktionary vía kaikki; MosaLingua; The Local).
- Next year sin artículo = el año que viene; "the next year" = el año siguiente a otro momento (British Council LearnEnglish; VOA Learning English).
- Happy New Year = saludo de Año Nuevo (Dictionary.com, "New Year's vs. New Year").
(Fuentes con enlace en `textos.md`.)
