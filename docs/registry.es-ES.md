# Publicar un catálogo firmado

[English](registry.md) · [简体中文](registry.zh-CN.md) · [日本語](registry.ja-JP.md) · [한국어](registry.ko-KR.md) · [Русский](registry.ru-RU.md) · **Español** · [Français](registry.fr-FR.md)

[Catálogo](../README.es-ES.md) · [Crear el ejemplo](develop.es-ES.md) · [Proceso de revisión](../CONTRIBUTING.es-ES.md)

Wivre obtiene por HTTPS un índice estático, su firma separada y el paquete seleccionado. Puedes alojarlos en tu propio dominio. Este repositorio distribuye los archivos desde [packages/](../packages/). Para el ejercicio usaremos un sitio de prueba independiente y tus propias claves.

## 1. Firma la primera versión

Completa primero el [ejercicio del proveedor](develop.es-ES.md). Sustituye `https://plugins.example.org/catalog` por la dirección HTTPS definitiva. Guarda las claves fuera del árbol de código y de la raíz del sitio web. Genéralas una sola vez. Restringe el acceso a `registry.key` y guarda una copia protegida para las renovaciones.

```sh
wivre-plugin keygen ../catalog-keys
wivre-plugin publish ./release-1 https://plugins.example.org/catalog \
  ../catalog-keys/registry.key ./example.provider-1.0.0.wivplug
```

`publish` crea un **directorio local nuevo**. La carga al servidor se hace por separado. Cada ejecución requiere una ruta de salida que aún no exista. Distribuye archivos `.wivplug` normales. Si has cifrado una copia para enviarla de forma privada, descífrala antes de publicarla o instalarla.

| Archivo | Contenido |
| --- | --- |
| `*.wivplug` | Paquete inmutable para cada combinación de ID y versión |
| `registry.json` | Bytes originales del índice con las URL, SHA-256, compatibilidad y `expires` |
| `registry.json.sig` | Firma Ed25519 de los bytes originales del índice |
| `registry.pub` | Clave pública en Base64 sin relleno. Compártela también por otra vía de confianza |

Sube primero los paquetes y cambia el índice y la firma a la vez. Usa rutas directas en el mismo servidor HTTPS, sin credenciales, parámetros de consulta, fragmentos ni redirecciones. Desactiva las transformaciones de JSON y de saltos de línea. Comprueba el acceso desde la red de la pasarela. Mantén disponibles las URL de paquetes ya publicados.

## 2. Añade la fuente

Como propietario, abre **Complementos → Mercado de complementos → Gestionar fuentes → Añadir fuente**. Indica un ID estable en minúsculas como `team`, un nombre, la URL completa de `registry.json` y la clave pública confirmada por otra vía. Pulsa **Verificar y guardar**. Puedes conservar también el catálogo sin conexión. Si el servidor gestiona la lista, la pantalla será de solo lectura.

Para gestionarla desde el servidor, asigna el siguiente arreglo a `WIVRE_PLUGIN_MARKETS`. Sustituye la URL y cambia `PUBLIC_KEY` por el contenido de `registry.pub`. La lista explícita sustituye al catálogo incluido. Admite hasta 16 fuentes. El arreglo vacío `[]` desactiva el mercado.

```json
[
  {
    "id": "team",
    "name": "Team",
    "indexURL": "https://plugins.example.org/catalog/registry.json",
    "verificationKey": "PUBLIC_KEY"
  }
]
```

Reinicia la pasarela tras modificar el entorno. Con Wivre Compose, escribe el JSON en una sola línea en el archivo `.env` del proyecto, encierra el valor entre comillas simples y vuelve a crear el servicio.

```sh
docker compose up -d --wait wivre
```

## 3. Practica la vuelta a la versión anterior

1. Usa otra pasarela en la que nunca hayas subido este ID manualmente. Instala y activa la versión `1.0.0` desde el catálogo. Empieza a añadir un canal y elige **My provider**. Confirma que solo aparece un modelo y cancela. [Haz una copia de seguridad](https://github.com/tinelese/wivre/blob/main/RECOVERY.md) de la pasarela, incluida la base de datos y los datos de los complementos.
2. En `sample/manifest.json` cambia la versión a `1.1.0` y añade `example-model-2` a `models`. Conserva el ID, el primer modelo y el paquete original. Firma el índice de ambas versiones con la misma clave.

```sh
wivre-plugin pack ./sample ./example.provider-1.1.0.wivplug
wivre-plugin publish ./release-2 https://plugins.example.org/catalog \
  ../catalog-keys/registry.key \
  ./example.provider-1.0.0.wivplug ./example.provider-1.1.0.wivplug
```

3. Publica el directorio nuevo y actualiza la lista. La pasarela puede conservar el índice hasta cinco minutos en caché. Revisa la fuente, la suma de comprobación y los permisos antes de actualizar. Comprueba el formulario del canal y vuelve a elegir `1.0.0`. La cantidad de modelos pasará de **uno a dos y de nuevo a uno** sin enviar solicitudes.
4. Vuelve a publicar el conjunto completo con la misma clave antes de `expires`. Cambia la versión si modificas cualquier byte del paquete. Volver a una versión anterior no revierte las migraciones ni los webhooks enviados. Al desinstalar se eliminan los datos de clave y valor del complemento.

## Si algo falla

- **Firma rechazada.** Asegúrate de que el índice y la firma correspondan al mismo lanzamiento y la clave pública sea correcta. Compara los bytes servidos con los archivos originales.
- **Falta una versión.** Revisa el reloj de la pasarela, la caducidad, la compatibilidad, la URL y la suma del paquete.
- **Conflicto de fuentes.** Conserva la instalación y compara el ID de la fuente, la URL, la clave y el método de instalación inicial. La [copia histórica](../legacy/) conserva los datos de los paquetes antiguos. Sus URL firmadas apuntan a la estructura anterior.
