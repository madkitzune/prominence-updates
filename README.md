# Обновления сборки Prominence II

Отсюда приложение `Prominence-Update.exe` берёт обновления нашей сборки.

- `manifest.json`: список файлов с контрольными суммами SHA-512 и текст «Что нового».
- `files/`: наши моды и настройки. Моды, которые есть на Modrinth, скачиваются прямо оттуда.

Файлы здесь меняет программа `Publish-Update.exe`, руками их править не нужно.

Моды других авторов в `files/`: [Hands-On Delight](https://modrinth.com/mod/handson-delight) (Pocky, MIT, пересобран под Farmer's Delight 2.4.1) и [Dynamic Resource Bars](https://github.com/muon-rw/DynamicResourceBars) 0.8.1 (Muon, GPLv3). Их лицензии указаны внутри jar.
