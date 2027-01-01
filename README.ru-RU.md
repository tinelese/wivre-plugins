# Каталог плагинов Wivre

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja-JP.md) · [한국어](README.ko-KR.md) · **Русский** · [Español](README.es-ES.md) · [Français](README.fr-FR.md)

[Создать плагин](docs/develop.ru-RU.md) · [Опубликовать каталог](docs/registry.ru-RU.md) · [Участвовать в проекте](CONTRIBUTING.ru-RU.md) · [Сообщить о проблеме](https://github.com/tinelese/wivre-plugins/issues/new?template=05-ru-RU.yml) · [Wivre](https://github.com/tinelese/wivre)

Здесь можно изучить исходный код каждого выпуска, выбрать плагин для Wivre или создать свой подписанный каталог по образцу. **Для автономной установки откройте Wivre.** Встроенный каталог работает без подключения к GitHub. Его содержимое зависит от версии шлюза.

> Для этих пакетов нужен Wivre SDK из исходного кода Beta 31. В Beta 30 используйте встроенный каталог.

## Выберите плагин

| Плагин | Функции и доступ | Исходный код | Пакет |
| --- | --- | --- | --- |
| DeepSeek | Заполняет адрес сервиса и модели. Ключ API пользователь добавляет в настройках канала. | [wivre.deepseek 2.1.0](plugins/wivre.deepseek/2.1.0/) | [`.wivplug`](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.deepseek-2.1.0.wivplug) |
| Обзор квот | По разрешению `read_channels` показывает доступность и время сброса. Отсутствие данных отмечается отдельно. | [wivre.quota 2.0.0](plugins/wivre.quota/2.0.0/) | [`.wivplug`](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.quota-2.0.0.wivplug) |
| Оповещения о переключении | По разрешению `webhook` отправляет идентификатор канала выбранному получателю. Оставьте `target` пустым, чтобы отключить уведомления. | [wivre.alerts 2.0.0](plugins/wivre.alerts/2.0.0/) | [`.wivplug`](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.alerts-2.0.0.wivplug) |
| Диагностика запросов | Хранит длительность, число токенов и маскированные идентификаторы ключей в хранилище плагина. Целевой размер журнала по умолчанию составляет 20 записей, диапазон от 1 до 50. | [wivre.diagnostics 2.0.0](plugins/wivre.diagnostics/2.0.0/) | [`.wivplug`](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.diagnostics-2.0.0.wivplug) |

Откройте **Плагины → Каталог плагинов** и выберите версию. Проверьте издателя, контрольную сумму и запрашиваемые разрешения, затем нажмите **Установить**. На вкладке **Установленные** проверьте настройки и включите плагин. Для шаблона DeepSeek начните добавление канала, выберите **DeepSeek** и перед сохранением сверьте идентификаторы моделей с документацией провайдера.

## Подключите онлайн-каталог

Используйте шлюз с поддержкой `.wivplug`. Перед первой установкой выберите источник будущих обновлений. Войдите как владелец и в каталоге плагинов откройте **Управление источниками → Добавить источник**. Задайте уникальный идентификатор, например `wivre-online`, отображаемое имя, адрес и ключ из таблицы. Сверьте открытый ключ по независимому доверенному каналу и нажмите **Проверить и сохранить**.

| Параметр | Значение |
| --- | --- |
| URL индекса | `https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/registry.json` |
| Открытый ключ Ed25519 | `eso5rn4JYggiG7O9cxfJvG/rLU8LIlpOjjMFEq5DaCc` |
| SHA-256 декодированного ключа | `cabc95ed1df3b3d60fc384da8f814fa208024ef1b7649c88cff577408183f7ad` |

[Подписанный индекс](packages/registry.json) · [Отдельная подпись](packages/registry.json.sig) · [Открытый ключ](packages/registry.pub) · [Код проверки](scripts/verify.py)

Wivre проверяет подпись и срок действия индекса, затем SHA-256 выбранного пакета. Перед [ручной загрузкой](docs/develop.ru-RU.md) сверьте файл с контрольной суммой из доверенного источника. Ручная установка и установка из каталога имеют разные источники. Смена идентификатора источника, URL или ключа может помешать обновлению. Сохраните текущую установку и [сделайте резервную копию шлюза](https://github.com/tinelese/wivre/blob/main/RECOVERY.md) перед сменой источника.

## Для разработчиков и сопровождающих

- [Создайте шаблон](docs/develop.ru-RU.md) с одним манифестом и проверьте его без отправки запроса.
- [Разместите каталог](docs/registry.ru-RU.md) и проверьте обновление и откат на отдельном тестовом шлюзе.
- [Предложите исходный код](CONTRIBUTING.ru-RU.md) в `plugins/<id>/<version>/`. В [папке выпусков](packages/) находятся подписанный каталог и неизменяемые пакеты.

Примеры включают разработки Wivre и AxonHub. См. [LICENSE](LICENSE) и [NOTICE](NOTICE). О проблемах безопасности сообщайте [по закрытому каналу](https://github.com/tinelese/wivre/blob/main/SECURITY.md).
