# Crear un ajuste predefinido de proveedor

[English](develop.md) · [简体中文](develop.zh-CN.md) · [日本語](develop.ja-JP.md) · [한국어](develop.ko-KR.md) · [Русский](develop.ru-RU.md) · **Español** · [Français](develop.fr-FR.md)

[Catálogo](../README.es-ES.md) · [Publicar una actualización](registry.es-ES.md) · [Cómo contribuir](../CONTRIBUTING.es-ES.md)

Al crear un canal, un ajuste predefinido rellena el protocolo, la dirección del servicio y la lista de modelos. Este ejemplo solo necesita un archivo JSON. Puedes comprobar el resultado sin JavaScript, credenciales ni solicitudes de red.

## 1. Crea el proyecto

Descarga el paquete de la CLI que corresponda a tu pasarela de prueba desde las [versiones de Wivre](https://github.com/tinelese/wivre/releases). Comprueba su SHA-256, añade `wivre-plugin` a PATH y confirma que la ayuda mencione `.wivplug`. Ejecuta el siguiente comando en un directorio vacío.

```sh
wivre-plugin init ./sample example.provider
```

Compara el archivo `sample/manifest.json` generado con este ejemplo. Durante el ejercicio, conserva la URL de muestra.

```json
{
  "schemaVersion": 1,
  "id": "example.provider",
  "name": "My provider",
  "version": "1.0.0",
  "axonhubVersion": "^1.0.0",
  "pluginApiVersion": 1,
  "providers": [
    {
      "id": "default",
      "name": "My provider",
      "protocol": "openai",
      "baseURL": "https://example.invalid/v1",
      "models": ["example-model"]
    }
  ]
}
```

Antes de distribuir el ajuste, elige un ID único en minúsculas con segmentos separados por puntos. Mantenlo entre versiones. `axonhubVersion` indica el intervalo de versiones base compatibles de la pasarela y `pluginApiVersion` indica la versión de la API del complemento. Para un proveedor real, copia de su documentación la dirección HTTPS y los ID exactos de los modelos. Elige el protocolo `openai` o `anthropic`. Cada usuario introduce sus credenciales en Canales.

## 2. Comprueba y empaqueta

```sh
wivre-plugin validate ./sample
wivre-plugin test ./sample
wivre-plugin pack ./sample ./example.provider-1.0.0.wivplug
```

`validate` y `test` cargan el complemento con el analizador de la pasarela. Ejecútalos solo con código de confianza. Mientras editas, `wivre-plugin dev ./sample` repite la comprobación. El analizador revisa las declaraciones, los recursos y las funciones exportadas. Comprueba también el comportamiento real en Wivre.

`pack` crea un archivo nuevo y muestra el ID, la versión y el SHA-256. Para verificar un paquete descargado, sustituye `SHA256` por los 64 caracteres hexadecimales en minúsculas que hayas confirmado por otra vía de confianza.

```sh
wivre-plugin verify ./example.provider-1.0.0.wivplug SHA256
```

## 3. Confirma el resultado

1. Accede como propietario a una pasarela de prueba, abre **Complementos → Subir paquete**, selecciona el archivo y revisa los permisos. Actívalo en la lista de complementos instalados.
2. Empieza a añadir un canal y selecciona **My provider**. Comprueba que aparecen `openai`, `https://example.invalid/v1` y `example-model`. Cancela antes de introducir credenciales o enviar solicitudes.
3. Desactiva el complemento y vuelve a abrir el selector. El ajuste debe desaparecer. Los canales existentes conservan los valores guardados. Usa otra pasarela para [probar la actualización desde el catálogo](registry.es-ES.md) y evitar conflictos con la instalación manual.

## Amplía el ejemplo

La [vista de cuotas](../plugins/wivre.quota/1.0.1/) usa `read_channels`. El [registro de diagnóstico](../plugins/wivre.diagnostics/1.0.1/) limita el historial. Las [alertas de conmutación por error](../plugins/wivre.alerts/1.0.1/) agrupan eventos repetidos antes de avisar por webhook. Sitúa el punto de entrada en `plugin.js`, los módulos compartidos en `lib/` y los recursos de la interfaz en `ui/`. Solicita solo los permisos y destinos de red imprescindibles.

La pasarela admite hasta 200 archivos, 5 MiB por paquete y por archivo, 20 MiB descomprimidos y 1 MiB para el `plugin.js` raíz. Si tu pasarela requiere el formato antiguo, ejecuta `wivre-plugin pack-legacy ./sample ./example.provider-1.0.0.axplugin` con una CLI compatible.

## Envío privado opcional

Para compartir una versión preliminar con un revisor, genera un archivo de contraseña fuera del repositorio. Limita la lectura al propietario y envíalo por separado del paquete cifrado. No uses la clave de firma del catálogo como contraseña.

```sh
wivre-plugin passgen ../review.passphrase
wivre-plugin seal ./example.provider-1.0.0.wivplug ./review.sealed.wivplug ../review.passphrase
```

Sustituye `SEALED_SHA256` por la suma que muestra `seal`, confirmada por otra vía. El destinatario puede verificar la copia cifrada, descifrarla y comparar la suma del archivo restaurado con la de `pack`. Solo se puede instalar o publicar el archivo descifrado. Nunca publiques dos formatos con el mismo ID y versión.

```sh
wivre-plugin verify ./review.sealed.wivplug SEALED_SHA256 ../review.passphrase
wivre-plugin unseal ./review.sealed.wivplug ./review.wivplug ../review.passphrase
```

[Funciones de enlace, páginas y permisos](https://github.com/tinelese/wivre/blob/main/docs/es/sdk.md) · [Cuotas del proveedor](https://github.com/tinelese/wivre/blob/main/docs/es/quota.md) · [Referencia de la API en inglés](https://github.com/tinelese/wivre/blob/main/docs/en/development/plugins.md)
