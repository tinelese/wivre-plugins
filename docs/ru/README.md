<h1 align="center"><img src="https://raw.githubusercontent.com/tinelese/wivre/main/frontend/public/wivre-mark.png" width="46" align="center" alt=""> Wivre Plugins</h1>

<p align="center">Четыре плагина для Wivre, исходный код и подписанный каталог.</p>
<p align="center"><a href="../../README.md">English</a> · <a href="../zh/README.md">简体中文</a> · <a href="../ja/README.md">日本語</a> · <a href="../ko/README.md">한국어</a> · <strong>Русский</strong> · <a href="../es/README.md">Español</a> · <a href="../fr/README.md">Français</a></p>
<p align="center"><a href="develop.md">Создать плагин</a> &nbsp;·&nbsp; <a href="registry.md">Опубликовать каталог</a> &nbsp;·&nbsp; <a href="contributing.md">Помочь проекту</a> &nbsp;·&nbsp; <a href="https://github.com/tinelese/wivre-plugins/issues/new?template=05-ru-RU.yml">Сообщить о проблеме</a></p>

---

В разделе «Плагины → Магазин плагинов» проверьте разрешения и нажмите «Установить». Настройте и включите плагин в списке установленных.

> Пакеты `.wivplug` ниже подходят для **Beta 31** и более новых версий. В **Beta 30** устанавливайте плагины из встроенного каталога.

| Плагин | Возможности и доступ | Пакет |
| --- | --- | --- |
| [DeepSeek](../../plugins/wivre.deepseek/2.1.0/) | Заполняет адрес и список моделей. Добавьте свой ключ API в настройках канала. | [2.1.0](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.deepseek-2.1.0.wivplug) |
| [Квоты](../../plugins/wivre.quota/2.0.0/) | Читает последние отчёты каналов с правом `read_channels`. Отсутствующий баланс остаётся неизвестным. | [2.0.0](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.quota-2.0.0.wivplug) |
| [Оповещения](../../plugins/wivre.alerts/2.0.0/) | При переключении канала отправляет уведомление через настроенный `webhook`. | [2.0.0](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.alerts-2.0.0.wivplug) |
| [Диагностика](../../plugins/wivre.diagnostics/2.0.0/) | По умолчанию хранит время обработки, число токенов и скрытые метки ключей последних 20 запросов. | [2.0.0](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.diagnostics-2.0.0.wivplug) |

<details>
<summary><strong>Проверка подписи каталога</strong></summary>

Проверьте издателя и обновляйте плагины из того же источника. При неожиданной смене ключа или адреса сохраните установку и свяжитесь с издателем.

[Индекс](../../packages/registry.json) · [Подпись](../../packages/registry.json.sig) · [Открытый ключ](../../packages/registry.pub) · [Код проверки](../../scripts/verify.py)

```text
https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/registry.json
Ed25519   eso5rn4JYggiG7O9cxfJvG/rLU8LIlpOjjMFEq5DaCc
SHA-256   cabc95ed1df3b3d60fc384da8f814fa208024ef1b7649c88cff577408183f7ad
```

</details>

---

[Wivre](https://github.com/tinelese/wivre) · [Безопасность](https://github.com/tinelese/wivre/security/policy) · [LICENSE](../../LICENSE) · [NOTICE](../../NOTICE) · Благодарности [AxonHub](https://github.com/looplj/axonhub)
