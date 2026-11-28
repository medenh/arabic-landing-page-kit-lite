# Arabic Landing Page Kit Lite

[English](../README.md) · [العربية](README.ar.md) · **Español** · [简体中文](README.zh-CN.md)

Un punto de partida gratuito y editable para páginas de servicios en árabe y con dirección RTL. Convierte un pequeño documento JSON en una página estática en tu ordenador, o utiliza la habilidad incluida con Codex o Claude Code.

**[Guía del proyecto (en inglés)](https://medenh.github.io/arabic-landing-page-kit-lite/) · [Demo en árabe](https://medenh.github.io/arabic-landing-page-kit-lite/demo/) · [Descargar Lite gratis (ZIP)](https://github.com/medenh/arabic-landing-page-kit-lite/archive/refs/heads/main.zip)**

Lite incluye un diseño adaptable, un generador en Python y un ejemplo ficticio. La página generada está en árabe: las cuatro traducciones de la documentación explican el kit, pero no añaden plantillas en otros idiomas.

![Ejemplo árabe en escritorio](images/demo-desktop.jpg)

[Ver el ejemplo móvil](images/demo-mobile.jpg) · [Abrir localmente la página incluida](../skills/arabic-landing-page-kit-lite/examples/ready-site/index.html)

## Pruébalo localmente

Descarga o clona este repositorio y abre una terminal en su carpeta principal. Necesitas Python 3.9 o posterior y un navegador moderno. El generador utiliza únicamente la biblioteca estándar: no requiere paquetes ni una clave de API.

```sh
python3 skills/arabic-landing-page-kit-lite/scripts/build_page.py --brief skills/arabic-landing-page-kit-lite/examples/brief.json --output work/my-page
```

Abre `work/my-page/index.html` en el navegador. El directorio de salida debe ser nuevo; no se sobrescriben directorios existentes. Modifica una copia del [documento de ejemplo](../skills/arabic-landing-page-kit-lite/examples/brief.json) y genera otro directorio. Conserva juntos los archivos HTML, CSS y JavaScript.

La página contiene una cabecera principal, entre 1 y 6 servicios, entre 1 y 4 pasos del proceso y un formulario de vista previa de contacto. El formulario valida la consulta y permite copiarla o descargarla localmente. No envía mensajes ni incluye servidor, CRM o base de datos de clientes. El negocio del ejemplo es ficticio; conserva el aviso de demostración cuando lo presentes como muestra.

## Usar la habilidad

Copia la carpeta **completa** [`skills/arabic-landing-page-kit-lite`](../skills/arabic-landing-page-kit-lite) a una de estas ubicaciones de tu proyecto:

| Entorno | Destino | Invocación |
|---|---|---|
| Codex | `.agents/skills/arabic-landing-page-kit-lite/` | `$arabic-landing-page-kit-lite` |
| Claude Code | `.claude/skills/arabic-landing-page-kit-lite/` | `/arabic-landing-page-kit-lite` |

Solicitud de ejemplo: «Utiliza esta habilidad para crear una página en árabe para mi negocio de servicios a partir del documento proporcionado. No inventes afirmaciones y explica la vista previa local del contacto». El acceso al asistente de IA es independiente; el generador también funciona sin suscripción de IA.

## Lite y el kit completo

| | Lite gratuita | Kit completo 1.2 |
|---|---|---|
| Diseño | Una nueva plantilla inicial en árabe RTL | Temas Stone, Ink y Studio |
| Flujo | Documento breve y generador local | Documento ampliado, generador y herramienta de verificación |
| Recursos | Ejemplo ficticio y estas guías | Más ejemplos, referencias y recursos incluidos |
| Contacto | Solo vista previa local | Vista previa y destinos configurables |

[Comprar Arabic Landing Page Kit completo en Gumroad](https://ahmediscape.gumroad.com/l/arabic-landing-page-kit?utm_source=github&utm_medium=repository&utm_campaign=lite&utm_content=readme_es): **49 USD Single**, para una persona identificada, o **149 USD Agency**, para hasta cinco usuarios internos de una misma organización compradora. Ambas ediciones de pago incluyen los mismos archivos funcionales y permiten entregar sitios web terminados a clientes según la licencia comercial incluida.

**Otro proyecto gratuito:** [Google Ads Workflow Kit Lite](https://github.com/medenh/google-ads-workflow-kit-lite) es una habilidad para revisar términos de búsqueda manualmente, con un ejemplo ficticio resuelto.

## Licencia

Este repositorio Lite utiliza la [licencia MIT](../LICENSE), que permite el uso comercial conservando el aviso requerido. El kit completo tiene una licencia comercial independiente y su compra es opcional. Ninguna edición incluye alojamiento, dominio, suscripción de IA ni promesas de resultados comerciales. Revisa el contenido real y la configuración de contacto antes de publicar el sitio de un cliente.
