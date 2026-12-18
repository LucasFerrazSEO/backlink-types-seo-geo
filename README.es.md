[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español**

# backlink-types-seo-geo

[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Code: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/backlink-types-seo-geo/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/backlink-types-seo-geo/actions/workflows/validate.yml)

Guía de los **tipos de backlinks** para SEO y Generative Engine Optimization (GEO). Va más allá de dofollow, nofollow, sponsored y ugc y clasifica 29 tipos, del enlace editorial al guest post pagado, con una pregunta que el atributo no responde. **¿Quién habla, la propia marca o alguien independiente?** Cada tipo trae la regla, el `rel` adecuado, su papel en SEO, su papel en GEO y la fuente.

Creado y mantenido por [Lucas Ferraz](https://lucasferraz.com), especialista en SEO y Generative Engine Optimization en Brasil, con contenido bajo CC BY 4.0 y código bajo licencia MIT. Para citarlo, use **Cite this repository** en GitHub (`CITATION.cff`).

## Respuesta rápida

- El atributo `rel` informa la relación **comercial o editorial** del enlace. No informa si la afirmación sobre la marca es independiente.
- El guest post, el publirreportaje, el comunicado de prensa, el perfil y el directorio son, en su mayor parte, **autodeclaración publicada en otra dirección**. Ayudan a repetir un hecho con consistencia y a llegar a lectores. No prueban el hecho.
- En SEO, el enlace pagado está permitido cuando lleva `sponsored` o `nofollow`. Sin el atributo, infringe la política de spam de Google.
- En GEO, la mención cuenta incluso sin enlace, y la fuente independiente es la que corrobora. Ningún atributo `rel` convierte un texto pagado en opinión de un tercero.
- Ningún tipo de enlace garantiza una posición en Google ni una cita de la IA.

## Contenido

- [Los dos ejes](#los-dos-ejes)
- [Atributos rel](#atributos-rel)
- [Tabla de tipos](#tabla-de-tipos)
- [Tipos en detalle](#tipos-en-detalle)
- [Qué es la autodeclaración](#qué-es-la-autodeclaración)
- [Qué ayuda en SEO y qué ayuda en GEO](#qué-ayuda-en-seo-y-qué-ayuda-en-geo)
- [Qué muestran los estudios](#qué-muestran-los-estudios)
- [Checklist antes de aceptar o publicar un enlace](#checklist-antes-de-aceptar-o-publicar-un-enlace)
- [FAQ](#faq)
- [Método y limitaciones](#método-y-limitaciones)
- [Fuentes](#fuentes)

## Los dos ejes

La mayoría de las listas de tipos de backlinks usa solo el primer eje. Esta guía usa los dos.

1. **Atributo del enlace:** lo que el código dice al buscador (sin atributo, `nofollow`, `sponsored`, `ugc`).
2. **Voz de la afirmación:** quién controla el texto alrededor del enlace.

| Voz | Quién controla el texto | Ejemplo | Qué sostiene |
|---|---|---|---|
| Independiente | Un tercero, sin acuerdo con la marca | Cobertura periodística, cita de un estudio | La afirmación de que otros reconocen la marca |
| Acordada | Hay pago, intercambio, alianza o aceptación del medio | Guest post, patrocinio, afiliado | Lo que dice la marca, con el alcance del medio |
| Autodeclarada | La propia marca | Perfil, directorio, comunicado de prensa | Hechos básicos y consistentes sobre la marca |
| Fabricada | Alguien que simula las otras tres | PBN, enlace comprado sin atributo | Nada, y crea riesgo |

## Atributos rel

| Valor | Cuándo usarlo | Cómo lo trata Google |
|---|---|---|
| Sin atributo (el "dofollow") | Enlace que el sitio recomienda por decisión propia | Busca e interpreta el enlace sin reservas |
| `rel="sponsored"` | Anuncio, publirreportaje, patrocinio, afiliado | Pista de que el enlace es pagado. Es el valor preferido en este caso |
| `rel="ugc"` | Comentarios, foros y otro contenido de usuarios | Pista de que el enlace vino de un usuario |
| `rel="nofollow"` | Cuando los otros valores no sirven y el sitio no quiere asociarse a la página | Pista para no asociar los sitios. Todavía se acepta en enlaces pagados |

- **`dofollow` no existe como valor de `rel`:** es el nombre informal del enlace sin atributo.
- **Los valores se pueden combinar:** `rel="ugc nofollow"` y `rel="ugc sponsored"` son válidos.
- **Desde 2019, los tres son pistas:** Google puede considerar o excluir el enlace, en vez de ignorarlo siempre.
- **Ninguno bloquea la indexación:** la página enlazada puede encontrarse por otros caminos.
- **Imágenes con enlace:** Google usa el `alt` de la imagen como texto ancla.

```html
<!-- Editorial -->
<a href="https://example.com/estudio">estudio sobre plazos de entrega</a>

<!-- Publirreportaje, patrocinio, afiliado -->
<a rel="sponsored" href="https://example.com/">Empresa Ejemplo</a>

<!-- Comentario de usuario -->
<a rel="ugc nofollow" href="https://example.com/">mi sitio</a>
```

Con base en [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links), [G-2019](https://developers.google.com/search/blog/2019/09/evolving-nofollow-new-ways-to-identify) y [G-LINKS](https://developers.google.com/search/docs/crawling-indexing/links-crawlable).

## Tabla de tipos

La columna de SEO resume la regla de Google cuando el tipo se usa como se describe. La columna de GEO es la lectura del autor, explicada en [Qué es la autodeclaración](#qué-es-la-autodeclaración).

<!-- BEGIN:matrix -->
| Tipo | De quién es la voz | `rel` | En SEO | En GEO |
|---|---|---|---|---|
| [Enlace editorial](#editorial-link) | Independiente | sin atributo | Puede contar como señal | Corrobora |
| [Cobertura de prensa (digital PR)](#press-coverage) | Independiente | sin atributo | Puede contar como señal | Corrobora |
| [Análisis o comparativa independiente](#independent-review) | Independiente | sin atributo | Puede contar como señal | Corrobora |
| [Cita de datos propios](#data-citation) | Independiente | sin atributo | Puede contar como señal | Corrobora |
| [Página de recursos con curaduría](#resource-page) | Independiente | sin atributo | Puede contar como señal | Corrobora |
| [Mención sin enlace](#unlinked-mention) | Independiente | no se aplica | Sin enlace, sin señal de enlace | Depende de quién escribió |
| [Referencia en Wikipedia](#wikipedia-reference) | Independiente | `nofollow` | Tráfico y descubrimiento; el atributo es una pista | Corrobora |
| [Recomendación de un usuario real](#community-recommendation) | Independiente | `ugc`, `nofollow` | Tráfico y descubrimiento; el atributo es una pista | Corrobora |
| [Guest post sin pago](#unpaid-guest-post) | Acordada | `nofollow` | Tráfico y descubrimiento; el atributo es una pista | Repite lo que dice la marca |
| [Guest post pagado o publirreportaje](#paid-guest-post) | Acordada | `sponsored` | Tráfico y descubrimiento; el atributo es una pista | Repite lo que dice la marca |
| [Inserción pagada de enlace (niche edit)](#link-insertion) | Acordada | `sponsored` | Tráfico y descubrimiento; el atributo es una pista | Repite lo que dice la marca |
| [Enlace de patrocinio](#sponsorship) | Acordada | `sponsored` | Tráfico y descubrimiento; el atributo es una pista | Repite lo que dice la marca |
| [Enlace de afiliado](#affiliate) | Acordada | `sponsored` | Tráfico y descubrimiento; el atributo es una pista | Repite lo que dice la marca |
| [Influencer o producto gratis para reseña](#influencer-gift) | Acordada | `sponsored` | Tráfico y descubrimiento; el atributo es una pista | Repite lo que dice la marca |
| [Enlace de socio, proveedor o cliente](#partner-link) | Acordada | depende del acuerdo | Puede contar como señal | Depende de quién escribió |
| [Enlace de testimonio](#testimonial-link) | Acordada | depende del acuerdo | Puede contar como señal | Depende de quién escribió |
| [Perfil social o profesional](#social-profile) | Autodeclarada | `nofollow`, `ugc` | Tráfico y descubrimiento; el atributo es una pista | Repite lo que dice la marca |
| [Directorio o ficha de empresa](#business-directory) | Autodeclarada | depende del acuerdo | Puede contar como señal | Repite lo que dice la marca |
| [Comunicado de prensa distribuido](#press-release) | Autodeclarada | `nofollow` | Tráfico y descubrimiento; el atributo es una pista | Repite lo que dice la marca |
| [Contenido republicado (Medium, LinkedIn)](#republished-content) | Autodeclarada | depende del acuerdo | Tráfico y descubrimiento; el atributo es una pista | Repite lo que dice la marca |
| [Repositorio, conjunto de datos o documentación](#repository-documentation) | Autodeclarada | `nofollow` | Tráfico y descubrimiento; el atributo es una pista | Repite lo que dice la marca |
| [Enlace entre sitios propios](#own-sites) | Autodeclarada | sin atributo | Puede contar como señal | Repite lo que dice la marca |
| [Crédito en el pie, tema o widget](#footer-credit-widget) | Autodeclarada | `nofollow` | Tráfico y descubrimiento; el atributo es una pista | Repite lo que dice la marca |
| [Comentario o publicación en foro hecha por la marca](#own-comment-forum) | Autodeclarada | `ugc`, `nofollow` | Tráfico y descubrimiento; el atributo es una pista | Repite lo que dice la marca |
| [Intercambio excesivo de enlaces](#excessive-exchange) | Fabricada | no se aplica | Infringe la política de spam | Riesgo, sin valor de prueba |
| [Enlace comprado sin atributo](#unmarked-paid-link) | Fabricada | no se aplica | Infringe la política de spam | Riesgo, sin valor de prueba |
| [Red privada de blogs (PBN)](#pbn) | Fabricada | no se aplica | Infringe la política de spam | Riesgo, sin valor de prueba |
| [Enlaces y menciones automatizados](#automated-links) | Fabricada | no se aplica | Infringe la política de spam | Riesgo, sin valor de prueba |
| [Enlace inyectado u oculto](#hacked-link) | Fabricada | no se aplica | Infringe la política de spam | Riesgo, sin valor de prueba |
<!-- END:matrix -->

## Tipos en detalle

### Voz independiente

<!-- BEGIN:voice-independent -->
<a id="editorial-link"></a>

#### Enlace editorial

- **Qué es:** Alguien enlaza la página por decisión propia, sin pago, intercambio ni pedido que condicione el enlace.
- **Regla:** No necesita atributo. No pida al autor que cambie el texto ancla por una palabra clave.
- **`rel`:** sin atributo.
- **SEO:** Puede contar como señal. **GEO:** Corrobora.
- **Fuentes:** [G-LINKS](https://developers.google.com/search/docs/crawling-indexing/links-crawlable), [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links), [QRG](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf).

<a id="press-coverage"></a>

#### Cobertura de prensa (digital PR)

- **Qué es:** Una redacción decide cubrir la empresa, el dato o el portavoz y escribe el texto.
- **Regla:** Enviar una propuesta es legítimo; pagar por la nota la convierte en publirreportaje. La nota sin enlace todavía vale como mención.
- **`rel`:** sin atributo.
- **SEO:** Puede contar como señal. **GEO:** Corrobora.
- **Fuentes:** [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links), [QRG](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf), [EARNED](https://arxiv.org/abs/2509.08919).

<a id="independent-review"></a>

#### Análisis o comparativa independiente

- **Qué es:** Un tercero prueba o compara opciones e incluye la marca según sus propios criterios.
- **Regla:** Producto gratis, comisión o pago elimina la independencia y exige identificación. Un ranking en el propio sitio es autodeclaración.
- **`rel`:** sin atributo.
- **SEO:** Puede contar como señal. **GEO:** Corrobora.
- **Fuentes:** [QRG](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf), [AHREFS-SELF](https://ahrefs.com/blog/self-promotional-content-ai-seo-experiment/).

<a id="data-citation"></a>

#### Cita de datos propios

- **Qué es:** Otro sitio usa un número, estudio o conjunto de datos que usted publicó y nombra la fuente.
- **Regla:** Publique método, fecha y muestra en una URL estable, para que quien cita pueda verificar.
- **`rel`:** sin atributo.
- **SEO:** Puede contar como señal. **GEO:** Corrobora.
- **Fuentes:** [G-AI](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links).

<a id="resource-page"></a>

#### Página de recursos con curaduría

- **Qué es:** Una universidad, asociación o especialista mantiene una lista de enlaces útiles y elige qué entra.
- **Regla:** Sugerir una página es legítimo. Una lista que acepta a quien paga o devuelve el enlace es un directorio de baja calidad o un intercambio.
- **`rel`:** sin atributo.
- **SEO:** Puede contar como señal. **GEO:** Corrobora.
- **Fuentes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links).

<a id="unlinked-mention"></a>

#### Mención sin enlace

- **Qué es:** La marca se nombra en el texto, sin enlace. No es un backlink, y está aquí porque importa en GEO.
- **Regla:** Pedir el enlace en una mención verdadera es legítimo. Google dice que buscar menciones no auténticas no ayuda tanto como parece.
- **`rel`:** no se aplica.
- **SEO:** Sin enlace, sin señal de enlace. **GEO:** Depende de quién escribió.
- **Fuentes:** [G-AI](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), [AHREFS-75K](https://ahrefs.com/blog/ai-overview-brand-correlation/), [AHREFS-AI](https://ahrefs.com/blog/ai-brand-visibility-correlations/).

<a id="wikipedia-reference"></a>

#### Referencia en Wikipedia

- **Qué es:** Un editor usa la página como fuente de una afirmación en un artículo.
- **Regla:** Los enlaces externos de los artículos llevan `nofollow`. Incluir el propio sitio es un conflicto de interés y convierte la referencia en autodeclaración.
- **`rel`:** `nofollow`.
- **SEO:** Tráfico y descubrimiento; el atributo es una pista. **GEO:** Corrobora.
- **Fuentes:** [G-2019](https://developers.google.com/search/blog/2019/09/evolving-nofollow-new-ways-to-identify), [QRG](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf), [OBS](https://en.wikipedia.org/wiki/Backlink).

<a id="community-recommendation"></a>

#### Recomendación de un usuario real

- **Qué es:** Un cliente o miembro de la comunidad recomienda la marca en un foro, grupo o sitio de preguntas.
- **Regla:** Responda con la cuenta identificada de la marca. Un usuario falso es fabricación, no comunidad.
- **`rel`:** `ugc`, `nofollow`.
- **SEO:** Tráfico y descubrimiento; el atributo es una pista. **GEO:** Corrobora.
- **Fuentes:** [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links), [G-AI](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), [FUDAN](https://arxiv.org/abs/2610.11932).
<!-- END:voice-independent -->

### Voz acordada

<!-- BEGIN:voice-arranged -->
<a id="unpaid-guest-post"></a>

#### Guest post sin pago

- **Qué es:** Usted escribe para otro sitio, con su firma, y el medio acepta el texto sin pago.
- **Regla:** Google acepta el guest post que informa al lector y recomienda con énfasis el `rel` adecuado en sus enlaces. La gran escala, el texto repetido o el ancla con palabra clave lo convierten en spam de enlaces. El medio decide el atributo.
- **`rel`:** `nofollow`.
- **SEO:** Tráfico y descubrimiento; el atributo es una pista. **GEO:** Repite lo que dice la marca.
- **Fuentes:** [G-2021](https://developers.google.com/search/blog/2021/07/link-tagging-and-link-spam-update), [G-2017](https://developers.google.com/search/blog/2017/05/a-reminder-about-links-in-large-scale), [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam).

<a id="paid-guest-post"></a>

#### Guest post pagado o publirreportaje

- **Qué es:** La empresa paga por publicar un artículo, sin importar quién lo escriba.
- **Regla:** Enlace con `sponsored` (`nofollow` también se acepta) y una etiqueta visible para el lector. Sin el atributo, es un enlace comprado. Para el sitio que aloja, también puede aplicarse la política de reputación del sitio.
- **`rel`:** `sponsored`.
- **SEO:** Tráfico y descubrimiento; el atributo es una pista. **GEO:** Repite lo que dice la marca.
- **Fuentes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [G-REP](https://developers.google.com/search/docs/essentials/spam-policies), [G-2021](https://developers.google.com/search/blog/2021/07/link-tagging-and-link-spam-update), [CDC](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm), [FTC](https://www.law.cornell.edu/cfr/text/16/255.5).

<a id="link-insertion"></a>

#### Inserción pagada de enlace (niche edit)

- **Qué es:** Pago para incluir un enlace en un artículo que ya existe.
- **Regla:** La misma regla de cualquier enlace pagado, `sponsored` e identificación. Suele venderse justamente sin el atributo, y entonces infringe la política.
- **`rel`:** `sponsored`.
- **SEO:** Tráfico y descubrimiento; el atributo es una pista. **GEO:** Repite lo que dice la marca.
- **Fuentes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links).

<a id="sponsorship"></a>

#### Enlace de patrocinio

- **Qué es:** Un evento, podcast, equipo o proyecto enlaza a quien lo patrocina.
- **Regla:** Legítimo con `sponsored`. La ganancia es audiencia y un hecho verificable, que la empresa apoyó el proyecto.
- **`rel`:** `sponsored`.
- **SEO:** Tráfico y descubrimiento; el atributo es una pista. **GEO:** Repite lo que dice la marca.
- **Fuentes:** [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links), [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam).

<a id="affiliate"></a>

#### Enlace de afiliado

- **Qué es:** Quien enlaza recibe comisión por la venta.
- **Regla:** Google pide `sponsored` en los enlaces de afiliado, creados a mano o de forma automática, y puede aplicar una acción manual cuando falta la marca.
- **`rel`:** `sponsored`.
- **SEO:** Tráfico y descubrimiento; el atributo es una pista. **GEO:** Repite lo que dice la marca.
- **Fuentes:** [G-2021](https://developers.google.com/search/blog/2021/07/link-tagging-and-link-spam-update), [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links), [FTC](https://www.law.cornell.edu/cfr/text/16/255.5).

<a id="influencer-gift"></a>

#### Influencer o producto gratis para reseña

- **Qué es:** Dinero, producto gratis u otro beneficio a cambio de contenido con enlace.
- **Regla:** Un producto a cambio de un enlace figura como spam de enlaces cuando el enlace no se marca. Use `sponsored` e identifique la relación en el contenido.
- **`rel`:** `sponsored`.
- **SEO:** Tráfico y descubrimiento; el atributo es una pista. **GEO:** Repite lo que dice la marca.
- **Fuentes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [QRG](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf), [FTC](https://www.law.cornell.edu/cfr/text/16/255.5), [CDC](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm).

<a id="partner-link"></a>

#### Enlace de socio, proveedor o cliente

- **Qué es:** Empresas con una relación real se nombran, como una lista de distribuidores o un caso publicado.
- **Regla:** Legítimo cuando el enlace informa al lector. Un contrato que exige el enlace, sin dejar que la otra parte lo califique, figura como spam de enlaces.
- **`rel`:** depende del acuerdo.
- **SEO:** Puede contar como señal. **GEO:** Depende de quién escribió.
- **Fuentes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links).

<a id="testimonial-link"></a>

#### Enlace de testimonio

- **Qué es:** Su empresa da un testimonio sobre un proveedor, que lo publica con un enlace a su sitio.
- **Regla:** Solo sobre lo que usted usó. Un descuento o servicio a cambio lo convierte en enlace pagado, con `sponsored`.
- **`rel`:** depende del acuerdo.
- **SEO:** Puede contar como señal. **GEO:** Depende de quién escribió.
- **Fuentes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [FTC](https://www.law.cornell.edu/cfr/text/16/255.5).
<!-- END:voice-arranged -->

### Voz autodeclarada

<!-- BEGIN:voice-self -->
<a id="social-profile"></a>

#### Perfil social o profesional

- **Qué es:** El enlace al sitio en la cuenta de la propia marca en LinkedIn, YouTube, Instagram y otros.
- **Regla:** Mantenga nombre, descripción y dirección iguales en todos. Las directrices de evaluadores dicen que las cuentas mantenidas por la empresa no son una fuente independiente sobre ella.
- **`rel`:** `nofollow`, `ugc`.
- **SEO:** Tráfico y descubrimiento; el atributo es una pista. **GEO:** Repite lo que dice la marca.
- **Fuentes:** [QRG](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf), [G-2019](https://developers.google.com/search/blog/2019/09/evolving-nofollow-new-ways-to-identify).

<a id="business-directory"></a>

#### Directorio o ficha de empresa

- **Qué es:** Ficha con nombre, dirección, teléfono y enlace, por lo general completada por la empresa.
- **Regla:** Elija directorios que usan los clientes. Los directorios de baja calidad figuran como spam de enlaces, y la ficha pagada pide `sponsored`.
- **`rel`:** depende del acuerdo.
- **SEO:** Puede contar como señal. **GEO:** Repite lo que dice la marca.
- **Fuentes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links).

<a id="press-release"></a>

#### Comunicado de prensa distribuido

- **Qué es:** Texto de la propia empresa, enviado a muchos sitios por un servicio de distribución.
- **Regla:** El ancla optimizada en comunicados distribuidos figura como spam de enlaces. Cien copias siguen siendo una fuente, la empresa. Si la distribución es pagada, use `sponsored`.
- **`rel`:** `nofollow`.
- **SEO:** Tráfico y descubrimiento; el atributo es una pista. **GEO:** Repite lo que dice la marca.
- **Fuentes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [G-REP](https://developers.google.com/search/docs/essentials/spam-policies).

<a id="republished-content"></a>

#### Contenido republicado (Medium, LinkedIn)

- **Qué es:** Su artículo publicado de nuevo en una plataforma abierta, con enlace al original.
- **Regla:** Publique antes en su sitio y use `rel=canonical` hacia el original donde la plataforma lo permita. Amplía el alcance, no es una segunda opinión.
- **`rel`:** depende del acuerdo.
- **SEO:** Tráfico y descubrimiento; el atributo es una pista. **GEO:** Repite lo que dice la marca.
- **Fuentes:** [G-2017](https://developers.google.com/search/blog/2017/05/a-reminder-about-links-in-large-scale), [FUDAN](https://arxiv.org/abs/2610.11932).

<a id="repository-documentation"></a>

#### Repositorio, conjunto de datos o documentación

- **Qué es:** Enlace en un proyecto que usted mismo publica, como este en GitHub.
- **Regla:** GitHub aplica `nofollow` a los enlaces del README. El valor independiente llega después, cuando otra persona usa y cita el proyecto.
- **`rel`:** `nofollow`.
- **SEO:** Tráfico y descubrimiento; el atributo es una pista. **GEO:** Repite lo que dice la marca.
- **Fuentes:** [G-2019](https://developers.google.com/search/blog/2019/09/evolving-nofollow-new-ways-to-identify), [OBS](https://en.wikipedia.org/wiki/Backlink).

<a id="own-sites"></a>

#### Enlace entre sitios propios

- **Qué es:** Sitios de la empresa, del fundador, del producto y del grupo que se enlazan entre sí.
- **Regla:** Legítimo cuando la propiedad es visible y el enlace ayuda al lector. Muchos sitios creados solo para enlazar forman una red privada.
- **`rel`:** sin atributo.
- **SEO:** Puede contar como señal. **GEO:** Repite lo que dice la marca.
- **Fuentes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [QRG](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf).

<a id="footer-credit-widget"></a>

#### Crédito en el pie, tema o widget

- **Qué es:** "Sitio creado por" en el pie de un cliente, o enlace incluido en un tema, sello o widget.
- **Regla:** Los enlaces distribuidos a gran escala en pies de página y los enlaces con palabra clave en widgets figuran como spam de enlaces. Use el nombre de la marca, `nofollow` y el consentimiento del cliente.
- **`rel`:** `nofollow`.
- **SEO:** Tráfico y descubrimiento; el atributo es una pista. **GEO:** Repite lo que dice la marca.
- **Fuentes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam).

<a id="own-comment-forum"></a>

#### Comentario o publicación en foro hecha por la marca

- **Qué es:** La empresa responde una pregunta y enlaza su propia página.
- **Regla:** Identifíquese y responda en la propia publicación. El ancla optimizada en comentarios y firmas figura como spam de enlaces.
- **`rel`:** `ugc`, `nofollow`.
- **SEO:** Tráfico y descubrimiento; el atributo es una pista. **GEO:** Repite lo que dice la marca.
- **Fuentes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [G-REL](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links), [FUDAN](https://arxiv.org/abs/2610.11932).
<!-- END:voice-self -->

### Voz fabricada

<!-- BEGIN:voice-manipulated -->
<a id="excessive-exchange"></a>

#### Intercambio excesivo de enlaces

- **Qué es:** "Enlázame y te enlazo" a escala, incluidos los esquemas de tres partes y las páginas de socios hechas solo para eso.
- **Regla:** La política habla de exceso. Dos empresas que se citan por un motivo real no son el objetivo.
- **`rel`:** no se aplica.
- **SEO:** Infringe la política de spam. **GEO:** Riesgo, sin valor de prueba.
- **Fuentes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam).

<a id="unmarked-paid-link"></a>

#### Enlace comprado sin atributo

- **Qué es:** "Dofollow" vendido por unidad o en paquete, con métricas de dominio como argumento.
- **Regla:** Pregunte al vendedor si acepta `sponsored`. La negativa muestra que lo que se vende es la señal de posicionamiento.
- **`rel`:** no se aplica.
- **SEO:** Infringe la política de spam. **GEO:** Riesgo, sin valor de prueba.
- **Fuentes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [G-MANUAL](https://support.google.com/webmasters/answer/9044175), [BING](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a).

<a id="pbn"></a>

#### Red privada de blogs (PBN)

- **Qué es:** Sitios mantenidos solo para enlazar a otros, muchas veces en dominios caducados y con dueño oculto.
- **Regla:** Bing menciona las redes privadas como infracción. En Google entra en spam de enlaces y, con un dominio reutilizado, en abuso de dominios caducados.
- **`rel`:** no se aplica.
- **SEO:** Infringe la política de spam. **GEO:** Riesgo, sin valor de prueba.
- **Fuentes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [BING](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a).

<a id="automated-links"></a>

#### Enlaces y menciones automatizados

- **Qué es:** Programas o servicios que crean enlaces, comentarios, perfiles o menciones en masa.
- **Regla:** La definición de spam de Google también cubre el intento de manipular respuestas de IA generativa en la Búsqueda, así que el "paquete de GEO" con menciones no escapa a la regla.
- **`rel`:** no se aplica.
- **SEO:** Infringe la política de spam. **GEO:** Riesgo, sin valor de prueba.
- **Fuentes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam), [G-AI](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide).

<a id="hacked-link"></a>

#### Enlace inyectado u oculto

- **Qué es:** Enlace colocado en un sitio sin permiso del dueño, o que el lector no puede ver.
- **Regla:** Es contenido pirateado, además de spam de enlaces. Si está en su sitio, trátelo como incidente de seguridad.
- **`rel`:** no se aplica.
- **SEO:** Infringe la política de spam. **GEO:** Riesgo, sin valor de prueba.
- **Fuentes:** [G-SPAM](https://developers.google.com/search/docs/essentials/spam-policies#link-spam).
<!-- END:voice-manipulated -->

## Qué es la autodeclaración

La autodeclaración es toda afirmación sobre la marca cuyo texto la marca escribió, pagó o aprobó, sin importar qué sitio la publique. "La empresa X es especialista en Y" en su propio sitio, en LinkedIn, en un guest post y en cien copias de un comunicado sigue siendo una sola fuente, la empresa X.

Las [directrices para evaluadores de calidad de Google](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf) siguen esta separación. La orientación al evaluador es desconfiar de lo que el sitio dice de sí mismo cuando hay conflicto de interés, buscar fuentes que la empresa no creó y, si las versiones difieren, quedarse con las fuentes independientes confiables (secciones 2.5 y 3.3). La reseña de un influencer pagado también se trata como menos confiable (sección 3.4). Los evaluadores no definen la posición de una página. El documento muestra lo que Google quiere que sus sistemas reconozcan.

### Para qué sirve la autodeclaración

- **Hacer legible el hecho:** nombre, categoría, ciudad, servicio, fundador y fecha iguales en todas partes.
- **Abrir la asociación:** una marca poco conocida pasa a tener texto que la vincula a una categoría.
- **Llevar el hecho a un sitio que la IA ya consulta:** el lugar pesó más que la cantidad en el experimento de la Universidad Fudan.
- **Llegar al lector del medio:** es el motivo más sólido para un guest post o publirreportaje.

### Para qué no sirve la autodeclaración

- **Probar calidad:** "la mejor", "líder" y "referente" piden una fuente que no sea la marca.
- **Simular consenso:** el mismo texto en muchos sitios tiene un solo origen.
- **Sustituir la prueba en la propia página:** casos, datos, método y autor identificado.

### Cómo un guest post puede valer más que una autodeclaración

- Lleve un hecho que el lector pueda verificar, como datos, un método publicado o un registro oficial, con enlace a la fuente.
- Escriba sobre el tema, y mencione la marca una vez, en el punto en que informa algo.
- Acepte la edición del medio. Cuanto más decide el editor, menos es el texto solo la voz de la marca.
- Identifique al autor, su vínculo con la empresa y el pago, si lo hubo.

## Qué ayuda en SEO y qué ayuda en GEO

| Pregunta | SEO | GEO |
|---|---|---|
| ¿El enlace tiene que existir? | Sí, para contar como enlace | No. La mención en texto también se lee |
| ¿Importa el `rel`? | Sí. Define si el enlace pagado cumple la política | Poca evidencia directa. En un estudio, follow y nofollow tuvieron una correlación casi igual |
| ¿Qué pesa más? | Enlaces editoriales de páginas relevantes, entre muchas otras señales | Fuentes independientes que coinciden, en sitios que la IA recupera |
| ¿Ayuda la cantidad? | A escala artificial, se vuelve spam | El lugar y la independencia cuentan más que el volumen |
| ¿Sirve el guest post? | Para audiencia y descubrimiento, con el `rel` adecuado | Para repetir un hecho con claridad. No es prueba independiente |
| ¿Qué es riesgoso? | Comprar una señal de posicionamiento | Comprar menciones para manipular la respuesta |

**En Google la regla es una sola.** La [política de spam](https://developers.google.com/search/docs/essentials/spam-policies) incluye el intento de manipular respuestas de IA generativa en la Búsqueda, y la [guía de IA generativa](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) dice que buscar menciones no auténticas no ayuda tanto como parece. [Bing](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a) incluye la compra de enlaces, las redes privadas y la promoción social artificial entre las prácticas que reducen el posicionamiento y la visibilidad en las respuestas de Copilot.

**Los enlaces todavía cuentan.** Google mantiene los sistemas de análisis de enlaces y PageRank entre sus [sistemas centrales de clasificación](https://developers.google.com/search/docs/appearance/ranking-systems-guide), y las respuestas de IA en la Búsqueda usan páginas recuperadas por esos sistemas.

### Por objetivo

| Objetivo | Tipos que sirven |
|---|---|
| Presentar una marca nueva con consistencia | Perfil, directorio relevante, repositorio, guest post con un hecho verificable |
| Ganar autoridad de enlaces | Enlace editorial, prensa, cita de datos propios, página de recursos |
| Ser recomendada en respuestas de IA | Análisis independiente, prensa, recomendación de un usuario real, mención sin enlace |
| Llegar a un público específico | Publirreportaje, patrocinio, afiliado, influencer, siempre identificados |

## Qué muestran los estudios

<!-- BEGIN:evidence -->
| Estudio | Qué encontró | Límite |
|---|---|---|
| [Ahrefs, 2025](https://ahrefs.com/blog/ai-overview-brand-correlation/) | En 75 mil marcas, las menciones de la marca en la web tuvieron una correlación de 0,664 con la presencia en AI Overviews, frente a 0,218 de la cantidad de backlinks. | Correlación, no causa. Dominios con DR superior a 40. Quien publica vende software de SEO. |
| [Ahrefs, 2025](https://ahrefs.com/blog/ai-brand-visibility-correlations/) | En ChatGPT, AI Mode y AI Overviews, las menciones de la marca en la web tuvieron correlaciones de 0,66 a 0,71, y las menciones en YouTube, cerca de 0,737. | Correlación, no causa. No separa menciones pagadas, propias e independientes. |
| [Semrush, 2025](https://www.semrush.com/blog/backlinks-ai-search-study/) | En mil dominios, los enlaces follow y nofollow tuvieron casi la misma correlación con las menciones en IA (Spearman de 0,504 y 0,509). | Correlación. Los sitios grandes acumulan ambos tipos, así que no muestra que un enlace nofollow cause la mención. Quien publica vende software de SEO. |
| [Ahrefs, 2026](https://ahrefs.com/blog/self-promotional-content-ai-seo-experiment/) | Con 34 páginas autopromocionales y 9.886 respuestas, el 82% de las nuevas menciones de una conferencia poco conocida llegó en respuestas que citaban esas páginas. En el producto ya conocido, el 6%. En el 43% de las respuestas que citaron una página sobre la conferencia, esta no fue mencionada. | Una empresa que probó sus propias marcas, en dominios fuertes, de febrero a mayo de 2026. |
| [arXiv 2610.11932, 2026](https://arxiv.org/abs/2610.11932) | 8 de 10 plataformas de búsqueda con IA citaron un concepto inventado en un plazo de siete días tras publicaciones comunes. Un artículo en un sitio que la plataforma ya citaba tuvo más impacto que más de 20 publicaciones equivalentes en sitios poco citados. | Preprint. Temas inventados, sin fuente competidora. Muestra una fragilidad de la búsqueda con IA, no un método para copiar. |
| [arXiv 2509.08919, 2025](https://arxiv.org/abs/2509.08919) | La búsqueda con IA mostró una fuerte preferencia por los medios ganados (fuentes de terceros con autoridad) frente al contenido de la marca y social, en comparación con la mezcla más equilibrada de Google. | Preprint de 2025, leído aquí por el resumen. "Ganado" no verifica si un artículo específico fue pagado. |
<!-- END:evidence -->

Ninguno de estos estudios aísla el efecto de un guest post pagado sobre la recomendación de la IA. Quien prometa ese número debe mostrar la medición.

## Checklist antes de aceptar o publicar un enlace

1. ¿Quién escribió el texto? Si fue la marca, cuéntelo como autodeclaración.
2. ¿Hubo dinero, producto, descuento, comisión o intercambio? Use `sponsored` e identifíquelo para el lector.
3. ¿El medio acepta `sponsored`? Si la respuesta es no, lo que se vende es la señal de posicionamiento.
4. ¿El enlace seguiría siendo útil si no existieran los buscadores? Si no, el único motivo es manipular.
5. ¿El ancla es el nombre de la marca o una descripción natural? La palabra clave exacta repetida es señal de un esquema.
6. ¿El mismo texto está en otros sitios? Las copias no suman fuentes.
7. ¿La afirmación sobre la marca tiene una prueba que el lector pueda abrir?
8. ¿Alguna fuente que la marca no controla dice lo mismo? Esa es la que corrobora.

**Identificar la publicidad también es un tema legal.** En Brasil, el [Código de Defensa del Consumidor](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) exige que la publicidad se identifique como tal de forma fácil e inmediata (art. 36). En Estados Unidos, la [16 CFR 255.5](https://www.law.cornell.edu/cfr/text/16/255.5) trata de la divulgación de vínculos entre quien recomienda y quien vende. El atributo `rel` habla con el buscador y no sustituye la etiqueta visible. Esta guía no es asesoría legal.

## FAQ

**¿El guest post es un backlink dofollow o nofollow?**
El guest post es un formato de contenido, y el atributo depende del medio. Google recomienda con énfasis el `rel` adecuado en los enlaces de guest posts y publicaciones patrocinadas. Si hubo pago, el valor indicado es `sponsored`. Si no lo hubo, `nofollow` es la opción conservadora, y la decisión es de quien publica.

**¿Está prohibido comprar backlinks?**
Comprar enlaces para publicidad no está prohibido por Google, siempre que el enlace lleve `sponsored` o `nofollow`. La infracción es comprar o vender enlaces para mejorar la posición. La consecuencia puede ser que el enlace no se tenga en cuenta o que el sitio reciba una acción manual, visible en Search Console.

**¿Sirve de algo un enlace nofollow?**
El enlace nofollow trae visitantes, ayuda a descubrir la página y Google lo trata como pista desde 2019. En GEO, el texto alrededor del enlace también se lee. Un nofollow en un medio que su público lee suele valer más que un enlace sin atributo en un sitio sin lectores.

**¿Un guest post pagado ayuda a ser recomendado por la IA?**
El guest post pagado puede colocar la marca en una página que la IA consulta, y el contenido sigue siendo lo que la marca dice de sí misma. Los estudios reunidos aquí no miden el guest post pagado por separado. En un experimento de autopromoción, el 43% de las respuestas que citaron una página sobre una conferencia no mencionó la conferencia.

**¿Debo rechazar (disavow) enlaces malos?**
La mayoría de los sitios no necesita la herramienta. [Google](https://support.google.com/webmasters/answer/2648487) indica el disavow solo cuando hay un número considerable de enlaces artificiales y estos causaron, o probablemente causen, una acción manual. Mal usada, la herramienta puede perjudicar el rendimiento del sitio.

**¿Cuántos backlinks se necesitan?**
Google no publica ningún número. Contar enlaces también oculta la diferencia que importa, porque diez fuentes independientes y diez copias del mismo comunicado suman diez enlaces y no tienen el mismo valor como prueba.

## Método y limitaciones

- Las reglas se leyeron en la documentación oficial el 2026-12-18, y cada tipo cita su fuente. La fecha de la fuente es la de su última actualización publicada, o `n/d` cuando la página no la informa.
- La división por voz y la columna de GEO son una **clasificación del autor**, apoyada en las directrices de evaluadores y en los estudios citados. Ningún buscador o empresa de IA publica esta tabla.
- Los estudios de correlación no prueban causa, y parte de ellos proviene de empresas que venden software de SEO.
- El `nofollow` de Wikipedia y GitHub se verificó en el HTML de una página de cada sitio el 2026-12-18. Las plataformas pueden cambiar.
- El autor dirige una agencia de SEO y tiene interés comercial en el tema. No hay patrocinio ni enlaces de afiliado.
- Quedaron fuera el código publicitario del CONAR (Brasil), porque el sitio oficial no abrió durante la verificación, y los precios de guest posts, porque no hay una fuente pública confiable.

## Fuentes

<!-- BEGIN:sources -->
| Id | Fuente | Quién publica | Fecha |
|---|---|---|---|
| G-SPAM | [Spam policies for Google web search (link spam)](https://developers.google.com/search/docs/essentials/spam-policies#link-spam) | Google | 2026-11-23 |
| G-REP | [Spam policies for Google web search (site reputation policy)](https://developers.google.com/search/docs/essentials/spam-policies) | Google | 2026-11-23 |
| G-REL | [Qualify your outbound links to Google](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links) | Google | 2025-12-10 |
| G-LINKS | [SEO Link Best Practices for Google](https://developers.google.com/search/docs/crawling-indexing/links-crawlable) | Google | 2025-12-10 |
| G-2019 | [Evolving "nofollow", new ways to identify the nature of links](https://developers.google.com/search/blog/2019/09/evolving-nofollow-new-ways-to-identify) | Google | 2019-09 |
| G-2021 | [A reminder on qualifying links and our link spam update](https://developers.google.com/search/blog/2021/07/link-tagging-and-link-spam-update) | Google | 2021-07 |
| G-2017 | [A reminder about links in large-scale article campaigns](https://developers.google.com/search/blog/2017/05/a-reminder-about-links-in-large-scale) | Google | 2017-05-25 |
| G-RANK | [A Guide to Google Search Ranking Systems](https://developers.google.com/search/docs/appearance/ranking-systems-guide) | Google | 2026-12-01 |
| G-AI | [Google's Guide to Optimizing for Generative AI Features on Google Search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) | Google | 2026-12-02 |
| G-MANUAL | [Manual actions report](https://support.google.com/webmasters/answer/9044175) | Google | n/d |
| G-DISAVOW | [Disavow links to your site](https://support.google.com/webmasters/answer/2648487) | Google | n/d |
| QRG | [Search Quality Rater Guidelines, sections 2.5, 3.3 and 3.4](https://static.googleusercontent.com/media/guidelines.raterhub.com/en//searchqualityevaluatorguidelines.pdf) | Google | 2026-12-10 |
| BING | [Bing Webmaster Guidelines](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a) | Microsoft | n/d |
| CDC | [Lei 8.078/1990 (Código de Defesa do Consumidor), arts. 36 a 38](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm) | Planalto | 1990 |
| FTC | [16 CFR 255.5, Disclosure of material connections](https://www.law.cornell.edu/cfr/text/16/255.5) | FTC, via Cornell LII | n/d |
| AHREFS-75K | [An Analysis of AI Overview Brand Visibility Factors (75K Brands Studied)](https://ahrefs.com/blog/ai-overview-brand-correlation/) | Ahrefs | 2025-05-26 |
| AHREFS-AI | [Top Brand Visibility Factors in ChatGPT, AI Mode, and AI Overviews (75k Brands Studied)](https://ahrefs.com/blog/ai-brand-visibility-correlations/) | Ahrefs | 2025-12-12 |
| AHREFS-SELF | [Self-Promotional Content Works, Until It Backfires (AI SEO Experiment)](https://ahrefs.com/blog/self-promotional-content-ai-seo-experiment/) | Ahrefs | 2026 |
| SEMRUSH | [Do Backlinks Still Matter in AI Search? Insights from 1,000 Domains](https://www.semrush.com/blog/backlinks-ai-search-study/) | Semrush | 2025-10-16 |
| FUDAN | [From Public Posts to AI-Search Citations: Measuring the Fragility of AI Search](https://arxiv.org/abs/2610.11932) | arXiv 2610.11932 | 2026-10-08 |
| EARNED | [Generative Engine Optimization: How to Dominate AI Search](https://arxiv.org/abs/2509.08919) | arXiv 2509.08919 | 2025-09-10 |
| OBS | [HTML of a Wikipedia article and of a GitHub README, read by the author](https://en.wikipedia.org/wiki/Backlink) | Lucas Ferraz | 2026-12-18 |
<!-- END:sources -->

Los datos están en [`data/backlinks.json`](data/backlinks.json) y [`data/backlinks.csv`](data/backlinks.csv). Para cambiarlos, edite el JSON y ejecute `python scripts/build.py`.

## Más información (en portugués de Brasil)

- [Qué es un backlink](https://lucasferrazseo.com/glossario/backlink/) (glosario de Lucas Ferraz SEO)
- [Cómo conseguir backlinks](https://lucasferrazseo.com/blog/seo-estrategico/como-conseguir-backlinks/) (blog de Lucas Ferraz SEO)
- [¿Vale la pena comprar backlinks?](https://lucasferrazseo.com/blog/seo-estrategico/comprar-backlinks/) (blog de Lucas Ferraz SEO)
- [Factores de posicionamiento de Google](https://lucasferraz.com/blog/fatores-de-ranqueamento-do-google/) (lucasferraz.com)

## Repositorios relacionados

- [diretorios-seo-local](https://github.com/LucasFerrazSEO/diretorios-seo-local): directorios brasileños para SEO local.
- [politicas-de-avaliacoes-online](https://github.com/LucasFerrazSEO/politicas-de-avaliacoes-online): reglas sobre reseñas pagadas e incentivadas por plataforma.
- [geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol): protocolo para medir citas de la IA.
- [awesome-generative-engine-optimization](https://github.com/LucasFerrazSEO/awesome-generative-engine-optimization): fuentes primarias sobre GEO.

## Autor y licencia

[Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com). Contenido bajo [CC BY 4.0](LICENSE) y código bajo [MIT](LICENSE-CODE). Las correcciones son bienvenidas, vea [CONTRIBUTING.md](CONTRIBUTING.md).
