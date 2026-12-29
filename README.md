# 亡者世界 · 航空学移植版构建

[![Build Forge 1.20.1](https://github.com/luomouzl/DC-Aeronautics-Build/actions/workflows/build.yml/badge.svg)](https://github.com/luomouzl/DC-Aeronautics-Build/actions/workflows/build.yml)

面向 Minecraft 1.20.1、Forge 和 Java 17。GitHub Actions 从 SHZSZHS 的四个非官方移植仓库编译六个模组。各仓库的提交版本固定在 [build.yml](.github/workflows/build.yml) 中。

## 下载构建结果

登录 GitHub，进入 [Actions](https://github.com/luomouzl/DC-Aeronautics-Build/actions/workflows/build.yml)，打开最近一次成功的运行，在页面下方 **Artifacts** 下载 **DC-Aeronautics-Forge-1.20.1**。以 `part-` 开头的文件是中间产物。合并包保留 30 天，仓库维护者可用 **Run workflow** 重新构建。

解压后，`mods/` 内有六个主 JAR。`SHA256SUMS.txt` 可供校验，`notices/` 保存各项目的许可、说明和对应源码链接。仓库首页的 **Download ZIP** 只包含构建脚本。

| 移植源码 | 模组 | 版本 |
| --- | --- | --- |
| [sable-DC](https://github.com/SHZSZHS/sable-DC/tree/64c1a8ef615734c79ea1f1cb05f83f2924e2a148) | Sable | 2.0.6 |
| [Simulated-Project-DC](https://github.com/SHZSZHS/Simulated-Project-DC/tree/b2cb45b7e936992d4d361167dc632ac2460cf5f0) | Simulated、Aeronautics、Offroad | 1.3.3 |
| [create-propulsion-simulated-DC](https://github.com/SHZSZHS/create-propulsion-simulated-DC/tree/0858244818c8c8102ccf0a02e0b80b7e9fb5e7f2) | 推进工程 | 2.1 |
| [aeronautics-utility-objects-DC](https://github.com/SHZSZHS/aeronautics-utility-objects-DC/tree/2aa964fa41d22bc0475fdd9bde01ffabfb83a977) | 传动与连结 | 0.2.9-1201-forge |

## 使用前

1. 先备份整个游戏实例和存档，用副本测试。构建只检查文件完整性和 Forge 元数据，未验证游戏启动或存档兼容性。
2. 另取 [作者的兼容配置与配套模组](https://github.com/SHZSZHS/DC-C-A-Compat/tree/9dc230664e4da8476bbd6a80325b94e522186521)，按其说明合并 `config/`、`kubejs/` 和 `mods/`，再放入本次构建的六个 JAR。避免同时安装三合一的 bundled 版本。
3. 客户端需自行从 [CurseForge](https://www.curseforge.com/minecraft/mc-mods/create-aeronautics) 获取官方 Create Aeronautics 1.21.1 JAR，完整放进实例的 **`resourcepacks/`** 并重启。请勿将这个 1.21.1 文件放进 `mods/`。移植版从中读取贴图、模型、声音和语言文件，详见[资源说明](https://github.com/SHZSZHS/Simulated-Project-DC/blob/b2cb45b7e936992d4d361167dc632ac2460cf5f0/README.md#original-assets-player-provided)。

各项目及其资源保留各自的版权与许可。本仓库未收录官方航空学资源或游戏存档。
