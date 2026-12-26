# Setvar Dictionaries

[简体中文](#简体中文) · [English](#english) · [Deutsch](#deutsch) · [Setvar Studio](https://github.com/aolie454-png/Setvar-Studio)

| 语言 · Language · Sprache | JSON | Source |
| --- | --- | --- |
| 简体中文 | [setvar-dictionary.zh.json](dist/setvar-dictionary.zh.json) | [zh](dictionaries/zh) |
| English | [setvar-dictionary.en.json](dist/setvar-dictionary.en.json) | [en](dictionaries/en) |
| Deutsch | [setvar-dictionary.de.json](dist/setvar-dictionary.de.json) | [de](dictionaries/de) |

## 简体中文

本仓库收录 OMSI 2 车辆的 Setvar 名称、功能说明、分类、位置和选项。Setvar Studio 2.1.1 内置三份独立词典，可在顶栏切换。需要更新时，点上表相应的 JSON 文件并下载原始文件。请先备份自己的词条，再通过 **预设 → 打开词典文件** 找到当前语言对应的文件。编辑保存后会自动重载。

词典位于 `%USERPROFILE%\.openomsi\`。旧版下载地址 [setvar-dictionary.json](dist/setvar-dictionary.json) 继续提供中文内容。首次创建新版中文文件时，程序会导入旧版词条并保留原文件。

### 投稿

1. 按语言选择 `dictionaries/zh`、`dictionaries/en` 或 `dictionaries/de`。通用变量放在 `global.json`，特定车系的内容放在 `vehicles/<车系文件夹名>.json`，名称须与 `OMSI 2\Vehicles\` 下目录对应。
2. 用实际车辆确认变量名、数值和可见效果。保留原始变量名，翻译显示文字。只知道一种语言时，可单独提交该语言。
3. 在本地运行下方验证命令，提交只改动 `dictionaries/` 下源文件的 Pull Request，由维护者审核和生成发布文件。

## English

Community translations for OMSI 2 Setvars in [Setvar Studio](https://github.com/aolie454-png/Setvar-Studio). Version 2.1.1 includes all three independent dictionaries. To update one, download the raw JSON from the table, select the corresponding language and use **Presets → Open dictionary file**. Back up personal edits before replacing the file. Saving reloads the active dictionary.

The files live in `%USERPROFILE%\.openomsi\`. The legacy [setvar-dictionary.json](dist/setvar-dictionary.json) download remains a copy of the Chinese file for earlier clients.

### Contributing

1. Choose a language under `dictionaries/<lang>/`. Edit `global.json` for common entries or `vehicles/<VehicleFolder>.json` for one pack. Use the folder name under `OMSI 2\Vehicles\`.
2. Test the variable and its values on the vehicle. Keep the original variable key. Translating one language at a time is fine.
3. Validate locally and submit a pull request with changes under `dictionaries/`. Maintainers review contributions and regenerate the distribution files.

## Deutsch

Die Wörterbücher enthalten Namen, Beschreibungen, Kategorien, Einbauorte und Optionen für OMSI-2-Fahrzeuge. Setvar Studio 2.1.1 enthält alle drei Sprachen. Zum Aktualisieren die gewünschte JSON-Datei als Rohdatei herunterladen und eigene Änderungen sichern. In Setvar Studio **Deutsch** wählen und die aktive Datei über **Vorlagen → Wörterbuch öffnen** bearbeiten. Die Datei `%USERPROFILE%\.openomsi\setvar-dictionary.de.json` wird nach dem Speichern neu geladen.

Allgemeine Übersetzungen gehören in `dictionaries/de/global.json`, fahrzeugspezifische Einträge in `dictionaries/de/vehicles/<Fahrzeugordner>.json`. Den Originalschlüssel beibehalten und die Optionen am Fahrzeug testen. Für Ergänzungen einen Pull Request mit den geänderten Quelldateien unter `dictionaries/` einreichen.

## JSON

```json
{
  "vis_wheel_caps": {
    "label": "Hubcaps",
    "description": "Change the hubcaps on both axles.",
    "category": "parts",
    "side": "exterior",
    "options": { "0": "None", "1": "Classic", "2": "Modern" }
  }
}
```

| Key | Format |
| --- | --- |
| `label` | Up to 80 characters |
| `description` | Up to 240 characters |
| `category` | `engine`, `gearbox`, `fuel`, `parts` |
| `side` | `exterior`, `interior` |
| `options` | Numeric keys and labels of up to 80 characters |

See the [schema](schema/dictionary.schema.json). Vehicle entries override global fields with the same name. Each language can be maintained separately.

## Validation and build

Use Python 3.10 or later. Contributors run the first command. Maintainers run all three when updating [dist](dist).

```shell
python scripts/validate.py
python scripts/merge.py
python scripts/merge.py --check
```

## License

[MIT](LICENSE)
