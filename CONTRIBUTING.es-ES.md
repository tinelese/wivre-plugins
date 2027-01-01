# Cómo contribuir al catálogo de Wivre

[English](CONTRIBUTING.md) · [简体中文](CONTRIBUTING.zh-CN.md) · [日本語](CONTRIBUTING.ja-JP.md) · [한국어](CONTRIBUTING.ko-KR.md) · [Русский](CONTRIBUTING.ru-RU.md) · **Español** · [Français](CONTRIBUTING.fr-FR.md)

[Catálogo](README.es-ES.md) · [Guía de desarrollo](docs/develop.es-ES.md) · [Guía de publicación](docs/registry.es-ES.md) · [Abrir una incidencia](https://github.com/tinelese/wivre-plugins/issues/new?template=06-es-ES.yml)

## Formas de participar

- **Informar de un problema.** Incluye el ID y la versión del complemento, la versión de la pasarela, la fuente de instalación, los pasos mínimos y el resultado esperado. Usa ejemplos ficticios. Elimina las credenciales y las solicitudes privadas de capturas y registros. Para problemas de seguridad, sigue el [procedimiento privado de Wivre](https://github.com/tinelese/wivre/blob/main/SECURITY.md).
- **Mejorar una guía o traducción.** Edita el archivo del idioma correspondiente. Mantén iguales los comandos, los nombres de los campos JSON y los ID de los complementos. Si cambias un paso técnico, actualiza las demás ediciones o indica en la solicitud de cambios qué queda pendiente.
- **Proponer un complemento.** Describe un caso concreto, los permisos mínimos y qué datos saldrán de la pasarela. Enlaza la incidencia relacionada si existe.

## Presentar el código para revisión

1. Crea un directorio `plugins/<id>/<version>/`. Usa un ID estable en minúsculas con segmentos separados por puntos y una nueva versión semántica. Mantén intactas las versiones publicadas. Incluye `manifest.json` y, si hacen falta, `plugin.js`, los módulos que importa y los recursos de `ui/`. Puedes añadir notas en un `README.md` en la raíz de la versión.
2. Identifica al autor, el origen, la revisión, la licencia y los cambios. Documenta la compatibilidad, los permisos, los destinos de red, la conservación de datos y cómo desactivar la función. Conserva las atribuciones obligatorias. Consulta [LICENSE](LICENSE) y [NOTICE](NOTICE).
3. Explica cómo instalarlo en una pasarela aislada, probar el funcionamiento normal, denegar permisos, comprobar el tratamiento de errores y volver a la versión anterior. Prueba las actualizaciones desde la misma fuente. Señala migraciones irreversibles y efectos externos. Adjunta pruebas sin datos privados si resultan útiles.
4. Abre una solicitud de cambios con el código y la documentación. Deja intactos `packages/` y `legacy/`. Excluye claves, configuraciones privadas, cachés de dependencias, copias de seguridad y archivos temporales.

## Cómo se publica

La [integración continua del catálogo](.github/workflows/catalog.yml) revisa los metadatos de las propuestas y compara los paquetes firmados con el código sin ejecutar los complementos. El comportamiento se comprueba por separado. El equipo revisa el código, los permisos y los resultados de la actualización. Los responsables empaquetan las versiones aprobadas, [firman el catálogo completo](docs/registry.es-ES.md) fuera del proceso de revisión y publican la salida sin cambios en `packages/`. La copia sin conexión de [Wivre](https://github.com/tinelese/wivre) se actualiza por separado con la revisión y las sumas correspondientes.
