[English](#english) | [简体中文](#%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87) | [日本語](#%E6%97%A5%E6%9C%AC%E8%AA%9E)

[![Ask DeepWiki](https://img.shields.io/badge/Ask_DeepWiki-blue)](https://deepwiki.com/MeidoPromotionAssociation/COM3D2.PluginTemplate)

# English

# COM3D2.PluginTemplate

A ready-to-use template for creating BepInEx plugins for COM3D2 (2.0, Unity 5.6.4) and COM3D2.5 (Unity 2022.3). It includes config binding, a sample IMGUI UI, a demo hotkey, Harmony patches, and conditional compilation.

Readme written by GPT-5 high

## Features

- BepInEx Config usages: Config.Bind, KeyboardShortcut, AcceptableValueRange, hot reload via SettingChanged
- Simple IMGUI demo UI, toggled by Ctrl + F6
- HarmonyLib patch example (prefix patch on ImportCM.LoadTexture)
- Conditional compilation for 2.0 vs 2.5 (Unity 2022.3) with dedicated build configs
- Unified logging via ManualLogSource
- Demonstrates how to use GitHub Actions to automatically build and release plugins



## Project layout

- `COM3D2.Example.Plugin/COM3D2.Example.Plugin.cs` — main plugin entry (`ExamplePluginMain`)
- `COM3D2.Example.Plugin/Patch1.cs` — Harmony patch samples
- `COM3D2.Example.Plugin/COM3D2.Example.Plugin.csproj` — build matrix, NuGet deps, and version derivation
- `COM3D2.Example.Plugin.slnx` — solution file
- `.github/workflows/auto_build.yml` — CI build workflow for push / PR
- `.github/workflows/release.yml` — tag-triggered automated GitHub Release workflow (with manual re-release support)
- `.github/scripts/` — version check (`version.py`), zip packaging (`package.py`), and multilingual release notes (`release_notes.py`)
- `.github/release-notes/template.md` — multilingual Release Notes template (English / Simplified Chinese / Japanese)



## Requirements

- Game: COM3D2 or COM3D2.5 (Unity 2022.3)
- BepInEx 5.x installed in the game directory
- JetBrains Rider (recommended) or Visual Studio
- .NET SDK 10 (recommended)
- Internet access to restore NuGet packages



## Build

1) Open the solution: `COM3D2.Example.Plugin.sln`
2) Choose one configuration:
   - `COM3D2-Debug` / `COM3D2-Release` → COM3D2 (Unity 5.6.4, `net35`)
   - `COM3D25_UNITY_2022-Debug` / `COM3D25_UNITY_2022-Release` → COM3D2.5 (Unity 2022.3, `net48`)
3) Build the project. Artifacts will be placed under:
   - `bin/Debug/COM3D2/` or `bin/Release/COM3D2/`
   - `bin/Debug/COM3D25/` or `bin/Release/COM3D25/`

NuGet feeds used are already declared in the csproj for Unity and COM3D2 game libs.


## Dependency Libraries

- While you can directly obtain the required libraries `Assembly-CSharp.dll` and `Assembly-CSharp-firstpass.dll` from the game's installation folder, you should not upload them to GitHub or similar sites.
- For automated builds and compliance, packages have been uploaded to BepinEx's NuGet repository [https://nuget.bepinex.dev](https://nuget.bepinex.dev/packages/com3d2.gamelibs) which you can [obtain](https://nuget.bepinex.dev/packages/com3d2.gamelibs) directly from this repository. This template is configured to use it.
- You can also obtain libraries such as UnityEngine.Modules from this NuGet repository.


## Install

- Copy the built plugin dll into your game directory under:
  - `BepInEx/plugins/`
- Launch the game once; the config will be generated at:
  - `BepInEx/config/Github.yourName.COM3D2.Example.Plugin.cfg`



## Usage

- Default hotkey: press `Ctrl + F6` to toggle the demo IMGUI panel
- Watch the console or `BepInEx/LogOutput.log` for messages



## Config entries

Section `[General]`:
- `Enabled` (bool, default: `true`) — enable/disable demo features
- `MaxCount` (int, default: `5`, range `1~10`) — counter upper bound
- `Greeting` (string, default: `Hello Maid!`) — greeting printed on Start

Section `[Shortcut]`:
- `ToggleUI` (KeyboardShortcut, default: `LeftControl + F6`) — toggle the demo UI

After editing and saving the cfg, hot reload is triggered via `Config.SettingChanged`.



## Harmony patch

- File: `Patch1.cs`
- Patch: prefix on `ImportCM.LoadTexture(...)`
- Behavior: logs the texture file being loaded; it does not block the original method



## Conditional compilation

- `#if COM3D25_UNITY_2022` branches implement version-specific logic
- Build configs define symbols automatically based on selection



## Development notes

- Main class: `ExamplePluginMain` (Awake/Start/Update/OnGUI/OnDestroy)
- Logger: `ExamplePluginMain.MyLogger`
- Patch registration: `Harmony.CreateAndPatchAll(typeof(Patch1), "Github.yourName.COM3D2.Example.Plugin.Patch1")`
- UI: simple IMGUI with HiDPI scaling helper



## Troubleshooting

- Plugin not loading? Ensure you built the correct configuration for your game version and copied the dll to `BepInEx/plugins/`.
- Check the log for: `COM3D2.Example.Plugin is loaded!` and Unity/game version prints.
- NuGet restore failed? Ensure network access; csproj already lists the required feeds.



## Automated Release

This template includes a complete GitHub Actions automated release example (`.github/workflows/release.yml`) with split least-privilege jobs (`build` has `contents: read`; only `publish` has `contents: write`):

1. **Single source of version**: Update `PluginVersion` in `COM3D2.Example.Plugin/COM3D2.Example.Plugin.cs`. The `.csproj` derives `AssemblyVersion` / `FileVersion` from it automatically, and the release workflow validates it against the git tag.
2. **Tag-triggered release**: Commit your changes, create a matching tag (e.g. `v0.1.0`), and push the tag:
   ```bash
   git tag v0.1.0
   git push origin v0.1.0
   ```
   - Tags containing a hyphen (e.g. `v0.1.0-rc1`) are automatically marked as GitHub **Pre-release** (while their base version `0.1.0` must still match `PluginVersion`).
   - Both `COM3D2.Example.Plugin-<version>.zip` and `COM3D25.Example.Plugin-<version>.zip` are packaged ready to extract into the game root (`BepInEx/plugins/...`).
3. **Multilingual release notes (EN / ZH / JA)**:
   - Rendered automatically from `.github/release-notes/template.md` and git commits since the previous tag.
   - Add a `zh: <Chinese summary>` (or `中文: ...`) / `ja: <Japanese summary>` (or `日本語: ...`) line in a commit body to populate the Chinese / Japanese changelogs; otherwise they fall back to the English subject.
   - To write custom release notes for a specific tag, add `.github/release-notes/<tag>.md` (takes precedence over the template).
4. **Re-releasing existing / older tags**:
   - Trigger the **Release** workflow manually (`workflow_dispatch`) from the Actions tab with an existing `tag`.
   - Release scripts are checked out separately from the workflow's own ref (`_ci_tools`), so older tags that predate `.github/scripts/` can still be built and re-published cleanly.
   - Existing hand-edited release bodies are preserved by default unless `regenerate_notes` is checked.



## Plugin identity

- BepInEx ID: `Github.yourName.COM3D2.Example.Plugin`
- Name: `COM3D2.Example.Plugin`
- Version: `0.0.1`



## License

The Unlicense


<br>
<br>
<br>
<br>

---

<br>
<br>
<br>
<br>

# 简体中文

# COM3D2 插件模板

一个可直接上手的 BepInEx 插件模板，兼容 COM3D2（2.0，Unity 5.6.4）与 COM3D2.5（Unity 2022.3）。内置配置绑定示例、IMGUI 示例界面、演示用快捷键、Harmony 补丁以及条件编译分支。

Readme 由 GPT-5 high 编写

## 功能特性

- BepInEx 配置示例：Config.Bind、KeyboardShortcut、AcceptableValueRange、SettingChanged 热重载
- 简单 IMGUI 示例界面，通过 Ctrl + F6 切换
- HarmonyLib 补丁示例（对 ImportCM.LoadTexture 的前缀补丁日志）
- 面向 2.0 与 2.5（Unity 2022.3）的条件编译与独立构建配置
- 使用 ManualLogSource 统一日志输出
- 演示如何使用 GitHub Actions 自动构建与自动发布（Release）插件



## 工程结构

- `COM3D2.Example.Plugin/COM3D2.Example.Plugin.cs` — 主插件入口 (`ExamplePluginMain`)
- `COM3D2.Example.Plugin/Patch1.cs` — Harmony 补丁示例
- `COM3D2.Example.Plugin/COM3D2.Example.Plugin.csproj` — 构建矩阵、NuGet 依赖与版本号推导
- `COM3D2.Example.Plugin.slnx` — 解决方案文件
- `.github/workflows/auto_build.yml` — push / PR 自动构建 workflow
- `.github/workflows/release.yml` — 打 tag 自动发布 GitHub Release workflow（支持手动补发旧版本）
- `.github/scripts/` — 版本校验（`version.py`）、zip 打包（`package.py`）与多语言发布说明生成（`release_notes.py`）
- `.github/release-notes/template.md` — 多语言 Release Notes 模板（英文 / 简体中文 / 日语）



## 环境要求

- 游戏：COM3D2 或 COM3D2.5（Unity 2022.3）
- 游戏目录已安装 BepInEx 5.x
- JetBrains Rider (推荐) 或 Visual Studio
- .NET SDK 10 (推荐)
- 可联网以恢复 NuGet 包



## 构建

1）打开解决方案：`COM3D2.Example.Plugin.sln`
2）选择构建配置：
- `COM3D2-Debug` / `COM3D2-Release` → COM3D2（Unity 5.6.4，`net35`）
- `COM3D25_UNITY_2022-Debug` / `COM3D25_UNITY_2022-Release` → COM3D2.5（Unity 2022.3，`net48`）
  3）构建项目，产物输出到：
- `bin/Debug/COM3D2/` 或 `bin/Release/COM3D2/`
- `bin/Debug/COM3D25/` 或 `bin/Release/COM3D25/`

csproj 已声明 Unity 与 COM3D2 相关 NuGet 源，构建时会自动还原依赖。


## Dependency libraries | 依赖库

- 虽然你可以从游戏安装文件夹内直接所需的库 `Assembly-CSharp.dll` `Assembly-CSharp-firstpass.dll` 但是你并不应该将其上传至 Github 等地。
- 为了自动构建与合规，有人在 BepinEx 的 [Nuget](https://nuget.bepinex.dev) 仓库上上传了包，你可以直接从那里[获取](https://nuget.bepinex.dev/packages/com3d2.gamelibs)本模板已配置使用。
- 你也可以在该 Nuget 仓库获取到 UnityEngine.Modules 库等。

## 安装

- 将生成的 dll 复制到游戏目录下：
    - `BepInEx/plugins/`
- 启动游戏一次，配置文件将生成于：
    - `BepInEx/config/Github.yourName.COM3D2.Example.Plugin.cfg`



## 使用方法

- 默认快捷键：按下 `Ctrl + F6` 切换示例 IMGUI 面板
- 可在控制台或 `BepInEx/LogOutput.log` 查看日志输出



## 配置项

`[General]` 部分：
- `Enabled`（布尔值，默认值：`true`）— 启用/禁用演示功能
- `MaxCount`（整数，默认值：`5`，范围：`1~10`）— 计数器上限
- `Greeting`（字符串，默认值：`Hello Maid!`）— 启动时打印的问候语

`[Shortcut]` 部分：
- `ToggleUI`（键盘快捷键，默认值：`LeftControl + F6`）— 切换演示 UI

编辑并保存配置文件后，将通过 `Config.SettingChanged` 触发热重载。



## Harmony 补丁

- 文件：`Patch1.cs`
- 补丁：对 `ImportCM.LoadTexture(...)` 的前缀补丁
- 行为：记录被加载的纹理文件，不阻止原方法执行



## 条件编译

- 通过 `#if COM3D25_UNITY_2022` 分支实现版本差异逻辑
- 根据所选构建配置自动定义编译常量



## Development notes | 开发提示

- 主类：`ExamplePluginMain`（Awake/Start/Update/OnGUI/OnDestroy）
- 日志：`ExamplePluginMain.MyLogger`
- 补丁注册：`Harmony.CreateAndPatchAll(typeof(Patch1), "Github.yourName.COM3D2.Example.Plugin.Patch1")`
- UI：简易 IMGUI，提供 HiDPI 缩放辅助


## Troubleshooting | 常见问题

- 插件未加载？请确认根据游戏版本选择了正确的构建配置，并将 dll 放入 `BepInEx/plugins/`。
- 检查日志中是否出现：`COM3D2.Example.Plugin is loaded!` 以及 Unity/游戏版本信息。
- NuGet 还原失败？检查网络访问；csproj 已包含需要的源。

## 自动发布（Automated Release）

本模板内置了完整的 GitHub Actions 自动发布示例（`.github/workflows/release.yml`），按最小权限拆分为 `build`（仅 `contents: read`）与 `publish`（仅发布阶段持有 `contents: write`）两个 job：

1. **版本号唯一来源**：修改 `COM3D2.Example.Plugin/COM3D2.Example.Plugin.cs` 中的 `PluginVersion` 常量即可。`.csproj` 会自动从中推导 `AssemblyVersion` / `FileVersion`，发布流程也会将其与 git tag 比对，防止漏改版本号。
2. **打 tag 自动发版**：提交更改后打上对应版本的 tag 并推送：
   ```bash
   git tag v0.1.0
   git push origin v0.1.0
   ```
   - 带连字符的 tag（例如 `v0.1.0-rc1`）会自动标记为 **Pre-release**（主版本号部分仍需与 `PluginVersion` 一致）。
   - 会自动构建并打包 `COM3D2.Example.Plugin-<version>.zip` 与 `COM3D25.Example.Plugin-<version>.zip`，解压至游戏根目录即可安装（`BepInEx/plugins/...`）。
3. **多语言 Release Notes（英 / 中 / 日）**：
   - 默认由 `.github/release-notes/template.md` 结合自上一个 tag 以来的提交记录自动生成。
   - 在提交正文中写入 `zh: 中文变更说明`（或 `中文: ...`）以及 `ja: 日本語の説明`（或 `日本語: ...`）即可自动填充中文/日文更新日志；未提供时回退使用英文提交标题。
   - 如需为某个版本手写专属说明，添加 `.github/release-notes/<tag>.md` 即可优先使用。
4. **补发 / 重新发布旧版本**：
   - 可在 GitHub Actions 页面手动触发 **Release** workflow（`workflow_dispatch`），填入仓库中已存在的 `tag`。
   - 构建阶段会从当前 workflow 所在分支单独稀疏检出 `.github/scripts/` 到 `_ci_tools`，因此即使目标旧 tag 当时还没有发布脚本，也能顺利构建和补发。
   - 若对应 Release 已存在，默认保留你在 GitHub 上手动修改过的正文，仅更新压缩包附件；勾选 `regenerate_notes` 才会覆盖正文。

---

## Plugin identity | 插件标识

- 插件 ID：`Github.yourName.COM3D2.Example.Plugin`
- 名称：`COM3D2.Example.Plugin`
- 版本：`0.0.1`


<br>
<br>
<br>
<br>

---

<br>
<br>
<br>
<br>

# 日本語

# COM3D2 プラグインテンプレート

COM3D2（2.0、Unity 5.6.4）および COM3D2.5（Unity 2022.3）に対応した、すぐに使える BepInEx プラグインテンプレートです。設定のバインド、サンプル IMGUI、デモ用ショートカットキー、Harmony パッチ、条件付きコンパイルの例が含まれています。

## 主な機能

- BepInEx の設定例：`Config.Bind`、`KeyboardShortcut`、`AcceptableValueRange`、`SettingChanged` によるホットリロード
- `Ctrl + F6` で開閉できるシンプルな IMGUI デモパネル
- HarmonyLib パッチの例（`ImportCM.LoadTexture` に対する Prefix パッチとログ出力）
- COM3D2（2.0）と COM3D2.5（Unity 2022.3）向けの条件付きコンパイルおよび専用ビルド構成
- `ManualLogSource` による統一されたログ出力
- GitHub Actions を使った自動ビルドおよび自動リリース（Release）のサンプル

## プロジェクト構成

- `COM3D2.Example.Plugin/COM3D2.Example.Plugin.cs` — メインプラグインエントリー（`ExamplePluginMain`）
- `COM3D2.Example.Plugin/Patch1.cs` — Harmony パッチのサンプル
- `COM3D2.Example.Plugin/COM3D2.Example.Plugin.csproj` — ビルド構成、NuGet 依存関係、およびバージョン自動導出
- `COM3D2.Example.Plugin.slnx` — ソリューションファイル
- `.github/workflows/auto_build.yml` — push / PR 向けの自動ビルドワークフロー
- `.github/workflows/release.yml` — タグのプッシュで自動実行される GitHub Release ワークフロー（過去タグの手動再リリースにも対応）
- `.github/scripts/` — バージョン検証（`version.py`）、zip パッケージング（`package.py`）、多言語リリースノート生成（`release_notes.py`）
- `.github/release-notes/template.md` — 多言語リリースノートテンプレート（英語 / 簡体字中国語 / 日本語）

## 動作環境・要件

- ゲーム：COM3D2 または COM3D2.5（Unity 2022.3）
- ゲームディレクトリに BepInEx 5.x が導入済みであること
- JetBrains Rider（推奨）または Visual Studio
- .NET SDK 10（推奨）
- NuGet パッケージを復元するためのインターネット接続

## ビルド方法

1. ソリューションファイルを開きます：`COM3D2.Example.Plugin.slnx`
2. ビルド構成を選択します：
   - `COM3D2-Debug` / `COM3D2-Release` → COM3D2（Unity 5.6.4、`net35`）
   - `COM3D25_UNITY_2022-Debug` / `COM3D25_UNITY_2022-Release` → COM3D2.5（Unity 2022.3、`net48`）
3. プロジェクトをビルドします。出力先は以下の通りです：
   - `bin/Debug/COM3D2/` または `bin/Release/COM3D2/`
   - `bin/Debug/COM3D25/` または `bin/Release/COM3D25/`

Unity および COM3D2 のゲームライブラリ用 NuGet フィードはすでに `.csproj` に設定されており、ビルド時に自動で復元されます。

## 依存ライブラリ

- `Assembly-CSharp.dll` や `Assembly-CSharp-firstpass.dll` などの必要なライブラリはゲームのインストールフォルダから直接取得することもできますが、GitHub 等へアップロードしないでください。
- 自動ビルドおよびライセンス準拠のため、BepInEx の NuGet リポジトリ [https://nuget.bepinex.dev](https://nuget.bepinex.dev/packages/com3d2.gamelibs) にパッケージが公開されており、そこから直接[取得](https://nuget.bepinex.dev/packages/com3d2.gamelibs)できます。本テンプレートはこれを使用するよう設定済みです。
- `UnityEngine.Modules` などのライブラリも同じくこの NuGet リポジトリから取得できます。

## インストール

- ビルドされたプラグイン DLL をゲームディレクトリ内の以下へコピーします：
  - `BepInEx/plugins/`
- ゲームを一度起動すると、設定ファイルが以下に生成されます：
  - `BepInEx/config/Github.yourName.COM3D2.Example.Plugin.cfg`

## 使い方

- デフォルトのショートカットキー：`Ctrl + F6` でデモ IMGUI パネルの表示 / 非表示を切り替え
- 動作ログはコンソールまたは `BepInEx/LogOutput.log` で確認できます

## 設定項目

`[General]` セクション：
- `Enabled`（bool、初期値：`true`）— デモ機能の有効 / 無効
- `MaxCount`（int、初期値：`5`、範囲：`1~10`）— カウンターの上限値
- `Greeting`（string、初期値：`Hello Maid!`）— `Start` 時に出力される挨拶メッセージ

`[Shortcut]` セクション：
- `ToggleUI`（KeyboardShortcut、初期値：`LeftControl + F6`）— デモ UI の表示切り替え

設定ファイルを編集して保存すると、`Config.SettingChanged` によってホットリロードが実行されます。

## Harmony パッチ

- ファイル：`Patch1.cs`
- 対象：`ImportCM.LoadTexture(...)` への Prefix パッチ
- 動作：読み込まれるテクスチャファイル名をログに記録します（元のメソッドの実行は妨げません）

## 条件付きコンパイル

- `#if COM3D25_UNITY_2022` 分岐により、ゲームバージョンごとの差異を実装できます
- 選択したビルド構成に応じてコンパイルシンボルが自動的に定義されます

## 開発メモ

- メインクラス：`ExamplePluginMain`（`Awake` / `Start` / `Update` / `OnGUI` / `OnDestroy`）
- ロガー：`ExamplePluginMain.MyLogger`
- パッチ登録：`Harmony.CreateAndPatchAll(typeof(Patch1), "Github.yourName.COM3D2.Example.Plugin.Patch1")`
- UI：HiDPI スケーリング補助付きのシンプルな IMGUI

## トラブルシューティング

- プラグインが読み込まれない場合：お使いのゲームバージョンに合ったビルド構成でビルドし、DLL を `BepInEx/plugins/` に配置しているか確認してください。
- ログに `COM3D2.Example.Plugin is loaded!` および Unity / ゲームのバージョン情報が出力されているか確認してください。
- NuGet の復元に失敗する場合：ネットワーク接続を確認してください（必要な NuGet フィードは `.csproj` に記載済みです）。

## 自動リリース（Automated Release）

本テンプレートには、最小権限で `build`（`contents: read`）と `publish`（`contents: write`）の 2 つのジョブに分離された GitHub Actions 自動リリースサンプル（`.github/workflows/release.yml`）が含まれています：

1. **バージョンの単一ソース化**：`COM3D2.Example.Plugin/COM3D2.Example.Plugin.cs` 内の `PluginVersion` 定数を更新するだけで、`.csproj` が `AssemblyVersion` / `FileVersion` を自動的に導出し、リリースワークフローも Git タグとの整合性を検証します。
2. **タグによる自動リリース**：変更をコミットした後、対応するバージョンのタグを作成してプッシュします：
   ```bash
   git tag v0.1.0
   git push origin v0.1.0
   ```
   - ハイフンを含むタグ（例：`v0.1.0-rc1`）は自動的に GitHub の **Pre-release** としてマークされます（ベースバージョン `0.1.0` は `PluginVersion` と一致している必要があります）。
   - `COM3D2.Example.Plugin-<version>.zip` と `COM3D25.Example.Plugin-<version>.zip` の両方が生成され、ゲームのルートディレクトリにそのまま解凍して導入できる構造（`BepInEx/plugins/...`）になります。
3. **多言語リリースノート（英 / 中 / 日）**：
   - デフォルトでは `.github/release-notes/template.md` と前回タグ以降のコミット履歴から自動生成されます。
   - コミット本文に `zh: ...`（または `中文: ...`）や `ja: 日本語の説明`（または `日本語: ...`）を記載すると、それぞれ中国語・日本語の変更点に反映されます（未記載の場合は英語のコミットタイトルにフォールバックします）。
   - 特定バージョンのリリースノートを手動で書きたい場合は、`.github/release-notes/<tag>.md` を追加するとテンプレートより優先して使用されます。
4. **既存タグ・過去タグの再リリース**：
   - Actions タブから **Release** ワークフローを手動実行（`workflow_dispatch`）し、リポジトリに存在する `tag` を指定できます。
   - ビルド段階ではワークフロー定義と同じ ref から `.github/scripts/` を `_ci_tools` に別途スパースチェックアウトするため、スクリプト導入前の過去タグでも問題なくビルド・再公開できます。
   - すでに Release が存在する場合、手動編集済みの本文はデフォルトで保持され、添付アーカイブのみが更新されます（`regenerate_notes` を有効にした場合のみ本文を再生成して上書きします）。

## プラグイン情報

- BepInEx ID：`Github.yourName.COM3D2.Example.Plugin`
- 名称：`COM3D2.Example.Plugin`
- バージョン：`0.0.1`

## ライセンス

The Unlicense

<br>
<br>
<br>
<br>
<br>
<br>

---

<br>
<br>
<br>
<br>
<br>
<br>


# KISS Rule

[KISS](https://www.kisskiss.tv/) is the company/brand that makes these games.

*This Project is not owned or endorsed by KISS.

*This MOD is outside the scope of KISS's customer support.

*KISS will take no responsibility for any problems incurred while using this MOD. 

*KISS cannot be held responsible for any problems that may arise when using MODs.

*If any problem occurs, please do not contact KISS.

```
KISS 規約
配布する場合は、利用者が目にする箇所に以下の記述を追記して下さい。

・原作がMOD作成者にある場合、又は、原作が「カスタムメイド3D2」のみに存在する内部データの場合、又は、原作が「カスタムメイド3D2」と「カスタムオーダーメイド3D2」の両方に存在する内部データの場合。
※MODはKISSサポート対象外です。
※MODを利用するに当たり、問題が発生してもKISSは一切の責任を負いかねます。
※「カスタムメイド3D2」か「カスタムオーダーメイド3D2」か「CR EditSystem」（KCES以降を含む）か「カスタムロマンスシティ3D3」を購入されている方のみが利用できます。
※「カスタムメイド3D2」か「カスタムオーダーメイド3D2」か「CR EditSystem」（KCES以降を含む）か「カスタムロマンスシティ3D3」上で表示する目的以外の利用は禁止します。
※これらの事項は https://kisskiss.tv/kiss/diary.php?no=558 を優先します。

・原作が「カスタムオーダーメイド3D2(GP01含む)」の内部データのみにある場合。
※MODはKISSサポート対象外です。
※MODを利用するに当たり、問題が発生してもKISSは一切の責任を負いかねます。
※「カスタムオーダーメイド3D2」か「CR EditSystem」（KCES以降を含む）か「カスタムロマンスシティ3D3」を購入されている方のみが利用できます。
※「カスタムオーダーメイド3D2」か「CR EditSystem」（KCES以降を含む）か「カスタムロマンスシティ3D3」上で表示する目的以外の利用は禁止します。
※「カスタムメイド3D2」上では利用しないで下さい。
※これらの事項は https://kisskiss.tv/kiss/diary.php?no=558 を優先します。

・原作が「CR EditSystem」（KCES以降を含む。「カスタムオーダーメイド3D2.5＋KCES2」を含む）の内部データのみにある場合。
※MODはKISSサポート対象外です。
※MODを利用するに当たり、問題が発生してもKISSは一切の責任を負いかねます。
※「CR EditSystem」（KCES以降を含む）を購入されている方のみが利用できます。
※「CR EditSystem」（KCES以降を含む）上で表示する目的以外の利用は禁止します。
※「カスタムメイド3D2」「カスタムオーダーメイド3D2」「カスタムロマンスシティ3D3」上では利用しないで下さい。
※同じKCES2であっても、「カスタムロマンスシティ3D3」に搭載のKCES2上では利用しないで下さい。
※これらの事項は https://kisskiss.tv/kiss/diary.php?no=558 を優先します。

・原作が「カスタムロマンスシティ3D3」（搭載のKCES2を含む）の内部データのみにある場合。
※MODはKISSサポート対象外です。
※MODを利用するに当たり、問題が発生してもKISSは一切の責任を負いかねます。
※「カスタムロマンスシティ3D3」を購入されている方のみが利用できます。
※「カスタムロマンスシティ3D3」上で表示する目的以外の利用は禁止します。
※「カスタムメイド3D2」「カスタムオーダーメイド3D2」「CR EditSystem」（KCES以降を含む）上では利用しないで下さい。
※同じKCES2であっても、「カスタムオーダーメイド3D2.5＋KCES2」上では利用しないで下さい。
※これらの事項は https://kisskiss.tv/kiss/diary.php?no=558 を優先します。
```

<br>
<br>
<br>