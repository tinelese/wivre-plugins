<h1 align="center"><img src="https://raw.githubusercontent.com/tinelese/wivre/main/frontend/public/wivre-mark.png" width="46" align="center" alt=""> Wivre Plugins</h1>

<p align="center">Cuatro complementos para Wivre con código fuente y catálogo firmado.</p>
<p align="center"><a href="../../README.md">English</a> · <a href="../zh/README.md">简体中文</a> · <a href="../ja/README.md">日本語</a> · <a href="../ko/README.md">한국어</a> · <a href="../ru/README.md">Русский</a> · <strong>Español</strong> · <a href="../fr/README.md">Français</a></p>
<p align="center"><a href="develop.md">Crear un complemento</a> &nbsp;·&nbsp; <a href="registry.md">Publicar un catálogo</a> &nbsp;·&nbsp; <a href="contributing.md">Contribuir</a> &nbsp;·&nbsp; <a href="https://github.com/tinelese/wivre-plugins/issues/new?template=06-es-ES.yml">Informar de un problema</a></p>

---

Abre **Complementos → Mercado**, revisa los permisos y elige **Instalar**. Configura y activa el complemento en **Instalados**.

> En **Beta 30** usa el catálogo integrado. Los archivos siguientes requieren la **versión preliminar de Beta 31 compilada desde el código fuente**.

| Complemento | Función y permisos | Paquete |
| --- | --- | --- |
| [DeepSeek](../../plugins/wivre.deepseek/2.1.0/) | Rellena la dirección y la lista de modelos. Añade tu clave de API en Canales. | [2.1.0](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.deepseek-2.1.0.wivplug) |
| [Cuota](../../plugins/wivre.quota/2.0.0/) | Lee el informe más reciente con `read_channels`. Los saldos sin datos figuran como desconocidos. | [2.0.0](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.quota-2.0.0.wivplug) |
| [Alertas](../../plugins/wivre.alerts/2.0.0/) | Envía avisos de conmutación por error al `webhook` configurado. | [2.0.0](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.alerts-2.0.0.wivplug) |
| [Diagnóstico](../../plugins/wivre.diagnostics/2.0.0/) | Guarda por defecto la duración, el número de tokens y las etiquetas de clave ocultas de las últimas 20 solicitudes. | [2.0.0](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.diagnostics-2.0.0.wivplug) |

<details>
<summary><strong>Verificar la firma del catálogo</strong></summary>

Comprueba el editor antes de instalar y usa la misma fuente para actualizar. Si cambian la clave o la URL sin previo aviso, conserva la instalación y consulta al editor.

[Índice](../../packages/registry.json) · [Firma](../../packages/registry.json.sig) · [Clave pública](../../packages/registry.pub) · [Código de verificación](../../scripts/verify.py)

```text
https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/registry.json
Ed25519   eso5rn4JYggiG7O9cxfJvG/rLU8LIlpOjjMFEq5DaCc
SHA-256   cabc95ed1df3b3d60fc384da8f814fa208024ef1b7649c88cff577408183f7ad
```

</details>

---

[Wivre](https://github.com/tinelese/wivre) · [Seguridad](https://github.com/tinelese/wivre/security/policy) · [LICENSE](../../LICENSE) · [NOTICE](../../NOTICE) · Agradecimientos [AxonHub](https://github.com/looplj/axonhub)
