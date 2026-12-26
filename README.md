# openOMSI Setvar Dictionaries

[English](#english) | [中文](#中文)

---

## English

Community-maintained variable name, description, category, and option dictionaries for [openOMSI-Setvar-Studio](https://github.com/aolie454-png/openOMSI-Setvar-Studio).

### Download

Download the auto-merged single file:

- [`dist/setvar-dictionary.json`](https://raw.githubusercontent.com/aolie454-png/openOMSI-Setvar-Dictionaries/main/dist/setvar-dictionary.json)

Save it to `%USERPROFILE%\.openomsi\setvar-dictionary.json` (or open the current file via **Presets → Open Dictionary File** in Setvar Studio and replace its contents). Setvar Studio reloads the file automatically.

### Contribute

Each vehicle pack has its own JSON file under `dictionaries/vehicles/` to avoid merge conflicts.

1. Fork this repository (or edit directly in the GitHub web UI).
2. Add or edit `dictionaries/vehicles/<VehicleFolder>.json` (folder name under `OMSI 2\Vehicles\`), or `dictionaries/global.json` for cross-vehicle variables.
3. Open a Pull Request. Do not manually edit `dist/setvar-dictionary.json`—it is regenerated automatically after merge.

#### Entry Format

```json
{
  "sv_front_lights_req": {
    "label": "Front Fog & Headlights",
    "description": "Controls front bumper fog lamps and headlight housing",
    "category": "parts",
    "side": "exterior",
    "options": {
      "0": "Standard",
      "1": "With fog lamps"
    }
  }
}
```

- `label` (string, max 80 chars): Display name shown in the list and 3D pin tooltip.
- `description` (string, max 240 chars): Short note explaining what the variable changes.
- `category` (optional): `engine`, `gearbox`, `fuel`, `parts` (or `引擎`, `变速箱`, `燃料`, `配件`).
- `side` (optional): `exterior`, `interior` (or `外观`, `内饰`).
- `options` (optional): Map of numeric value string to display label.

### Review Process

All submissions go through Pull Requests:

1. **Automated CI check**: Validates UTF-8 JSON syntax, allowed fields, category/side values, string lengths, safe filenames, and ensures only files under `dictionaries/` are modified.
2. **Maintainer review**: Direct pushes to `main` are blocked. A maintainer (`CODEOWNERS`) reviews accuracy before merging.
3. **Auto-build**: Merging into `main` automatically rebuilds `dist/setvar-dictionary.json`.

### Local Validation

```bash
python scripts/validate.py
python scripts/merge.py
```

### License

[MIT](LICENSE)

---

## 中文

[openOMSI-Setvar-Studio](https://github.com/aolie454-png/openOMSI-Setvar-Studio) 的社区变量词典仓库，统一收录各车型 Setvar 的名称、说明、分类、外观/内饰归属与选项名称。

### 下载使用

直接下载自动合并后的单文件词典：

- [`dist/setvar-dictionary.json`](https://raw.githubusercontent.com/aolie454-png/openOMSI-Setvar-Dictionaries/main/dist/setvar-dictionary.json)

放到 `%USERPROFILE%\.openomsi\setvar-dictionary.json`（或在 Setvar Studio 中点 **预设 → 打开词典文件** 后覆盖保存），程序会自动热重载。

### 上传 / 投稿词典

每个车系在 `dictionaries/vehicles/` 下使用独立的 JSON 文件，避免多人同时修改产生冲突。

1. Fork 本仓库（或直接在 GitHub 网页端添加/编辑文件）。
2. 在 `dictionaries/vehicles/<车辆文件夹名>.json` 中新增或补充条目（文件夹名与 `OMSI 2\Vehicles\` 下的目录名一致；通用变量放在 `dictionaries/global.json`）。
3. 提交 Pull Request。**不要手动修改 `dist/setvar-dictionary.json`**，合并后会自动重新生成。

> 提示：在 Setvar Studio 中点 **预设 → 导出本车变量到词典** 可先自动生成当前车型的活动变量骨架，补全中文名和说明后直接提交即可。

#### 条目格式

```json
{
  "sv_front_lights_req": {
    "label": "前雾灯与大灯组",
    "description": "控制前保险杠雾灯及前灯造型",
    "category": "配件",
    "side": "外观",
    "options": {
      "0": "默认样式",
      "1": "带前雾灯"
    }
  }
}
```

- `label`（必填/可选，≤ 80 字）：列表与 3D 圆点显示的简称。
- `description`（可选，≤ 240 字）：简明说明修改的部位或效果。
- `category`（可选）：`引擎`、`变速箱`、`燃料`、`配件`（或 `engine`、`gearbox`、`fuel`、`parts`）。
- `side`（可选）：`外观`、`内饰`（或 `exterior`、`interior`）。
- `options`（可选）：数值字符串到选项显示名的映射。

### 审核机制

所有上传均通过 Pull Request 进入审核流程：

1. **自动校验（CI）**：提交 PR 后自动运行格式与安全检查，校验 UTF-8 JSON 语法、字段白名单、分类/内外饰枚举值、字符长度与文件名规范，禁止修改 `dictionaries/` 以外的文件。
2. **人工审核（分支保护 + CODEOWNERS）**：`main` 分支禁止直接推送，每个 PR 均需通过自动校验并由维护者人工核对无误后才能合并。
3. **自动打包发布**：PR 合并后，GitHub Actions 自动将 `dictionaries/` 下的全部词典合并生成最新的 `dist/setvar-dictionary.json`。

### 本地校验

```bash
python scripts/validate.py
python scripts/merge.py
```

### 开源协议

[MIT](LICENSE)
