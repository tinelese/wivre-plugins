# Mercado de complementos de Wivre

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja-JP.md) · [한국어](README.ko-KR.md) · [Русский](README.ru-RU.md) · **Español** · [Français](README.fr-FR.md)

[Crear un complemento](docs/develop.es-ES.md) · [Publicar un catálogo](docs/registry.es-ES.md) · [Contribuir](CONTRIBUTING.es-ES.md) · [Informar de un problema](https://github.com/tinelese/wivre-plugins/issues/new?template=06-es-ES.yml) · [Wivre](https://github.com/tinelese/wivre)

Consulta el código de cada versión, instala un complemento en Wivre o usa los ejemplos para publicar tu propio catálogo firmado. **Para instalar sin conexión, empieza en Wivre.** El catálogo incluido funciona sin acceder a GitHub y su contenido depende de la versión de la pasarela.

## Elige un complemento

| Complemento | Función y acceso | Código fuente | Paquete |
| --- | --- | --- | --- |
| DeepSeek | Rellena la dirección del servicio y los modelos. Cada usuario añade su clave API en Canales. | [wivre.deepseek 1.1.1](plugins/wivre.deepseek/1.1.1/) | [`.wivplug`](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.deepseek-1.1.1.wivplug) |
| Resumen de cuotas | Usa `read_channels` para mostrar la disponibilidad y el próximo restablecimiento. Indica si el proveedor aún no ha enviado datos. | [wivre.quota 1.0.1](plugins/wivre.quota/1.0.1/) | [`.wivplug`](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.quota-1.0.1.wivplug) |
| Alertas de conmutación | Usa `webhook` para enviar el ID del canal al destino configurado. Deja `target` vacío para silenciarlas. | [wivre.alerts 1.0.1](plugins/wivre.alerts/1.0.1/) | [`.wivplug`](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.alerts-1.0.1.wivplug) |
| Diagnóstico de solicitudes | Guarda duración, número de tokens e identificadores enmascarados en el almacenamiento del complemento. El historial se ajusta a 20 registros de forma predeterminada y admite de 1 a 50. | [wivre.diagnostics 1.0.1](plugins/wivre.diagnostics/1.0.1/) | [`.wivplug`](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.diagnostics-1.0.1.wivplug) |

Abre **Complementos → Mercado de complementos** y selecciona una versión. Comprueba el editor, la suma de verificación y los permisos solicitados. Pulsa **Instalar**, revisa la configuración y activa el complemento en **Instalados**. Para probar el ajuste de DeepSeek, empieza a añadir un canal, selecciona **DeepSeek** y contrasta los ID de los modelos con la documentación del proveedor antes de guardar.

## Conecta el catálogo en línea

Usa una pasarela compatible con `.wivplug`. Antes de instalar por primera vez, elige qué fuente usarás para las actualizaciones. Como propietario, abre **Gestionar fuentes → Añadir fuente** en el mercado. Introduce un ID único como `wivre-online`, un nombre, la URL y la clave de la tabla. Confirma la clave pública por otra vía de confianza antes de pulsar **Verificar y guardar**.

| Parámetro | Valor |
| --- | --- |
| URL del índice | `https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/registry.json` |
| Clave pública Ed25519 | `eso5rn4JYggiG7O9cxfJvG/rLU8LIlpOjjMFEq5DaCc` |
| SHA-256 de la clave decodificada | `cabc95ed1df3b3d60fc384da8f814fa208024ef1b7649c88cff577408183f7ad` |

[Índice firmado](packages/registry.json) · [Firma separada](packages/registry.json.sig) · [Clave pública](packages/registry.pub) · [Código de verificación](scripts/verify.py)

Wivre valida la firma y la vigencia del índice y después comprueba el SHA-256 del paquete seleccionado. Antes de una [carga manual](docs/develop.es-ES.md), verifica el archivo con una suma de confianza. La instalación manual y la instalación desde el catálogo tienen orígenes distintos. Cambiar el ID de la fuente, la URL o la clave puede impedir la actualización. Conserva la instalación actual y [haz una copia de seguridad de la pasarela](https://github.com/tinelese/wivre/blob/main/RECOVERY.md) antes de cambiar de fuente.

## Para autores y responsables del catálogo

- [Crea un ajuste predefinido](docs/develop.es-ES.md) con un solo manifiesto y comprueba el resultado sin enviar solicitudes.
- [Aloja un catálogo](docs/registry.es-ES.md) y practica la actualización y la vuelta a la versión anterior en una pasarela de prueba.
- [Envía código fuente](CONTRIBUTING.es-ES.md) en `plugins/<id>/<version>/`. El [directorio de distribución](packages/) contiene el catálogo firmado y los paquetes inmutables.
- El [archivo histórico](legacy/) conserva cinco paquetes `.axplugin` y el índice firmado original. Las URL antiguas corresponden a la estructura anterior. Usa el archivo para comprobar el origen y recuperar versiones.

Los ejemplos incluyen aportaciones de Wivre y AxonHub. Consulta [LICENSE](LICENSE) y [NOTICE](NOTICE). Para cuestiones de seguridad, sigue las [instrucciones de comunicación privada](https://github.com/tinelese/wivre/blob/main/SECURITY.md).
