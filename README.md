# 网易《我的世界》中国版 竖屏末版 UI 资源包（3.1.34.264797）

网易我的世界手机版在 **2025-01-10 更新 3.2 时下线了竖屏主页**，本仓库收录的是 3.1 分支最后一个热更
**3.1.34.264797**（清单时间 2025-01-15）的官方 UI 资源包。

## 来源

- 官方补丁 CDN（无签名）`https://g79-102.gph.netease.com/android_3.1.34.264797/3.1.34.264797/android/manifest.zip`
- 按 manifest 的 `assets` 列表下载全部 634 个 `ccui_packs`（原 API 的 `pathUrl` 字段）
- 完整 APK 直链（g79.gdl.netease.com）现已全部要求 `key1/key2` 签名，403，拿不到，所以只有资源包，没有 dex/so

## 目录

| 路径 | 说明 |
|---|---|
| `manifest_3.1.34.264797.json` | 官方 manifest（asset 列表：路径、大小、md5） |
| `packs/ccui_packs/<xx>/<hash>.{1,2,3}` | 原始资源包 |
| `ui_scripts.txt` | 从资源包中提取到的全部 UIScript 名（.plist / .csb） |
| `mainscreen_names.txt` | 与主页（mainscreen）相关的节点/贴图/脚本名 |
| `tools/scan_ui.py` | 提取脚本 |

## 文件类型

- `.1` PNG 图集（139 个）
- `.2` KTX 纹理（139 个）
- `.3` UI 描述：291 个 FlatBuffer 节点树（控件类型/控件名/字体/贴图/文本）+ 60 个 bplist 图集索引（Cocos plist 格式的帧数据，用 `bplist.py` 解析）
- bplist 索引里的 `metadata.realTextureFileName` 是图集逻辑文件名，在 manifest 的 asset 路径里能对应回 `.1` PNG

## 常用脚本

- 主页：`UIScript/auto_system_mainscreen_0_ui.plist`、`dynamic_mainscreen_0_ui.plist`
- 主页节点：`csd/mainscreen/node_mainscreen_download(_new).csb`、`node_mainscreen_player_info.csb`、`vx_mainscreen_fangkuai.csb`、`vx_mainscreen_lizi.csb`、`vx_saoguang_loop.csb`
- 主页动作按钮：`img_icon_jump / img_icon_run / img_icon_squat` →
  `mainscreen_icon_actionjump.png`、`mainscreen_icon_actionrun.png`、`mainscreen_icon_actionsquat.png`
- 联机大厅：`auto_system_gameplay_0_ui.plist` / `auto_system_gameplay_1_ui.plist`
  （online_game_recommended_item / online_game_love_item / online_game_mine_item / online_room_prefecture_item ...）
- 租赁服：`auto_system_lease_0_ui.plist`、`auto_system_lease_1_ui.plist`、`auto_system_lease_lease_room_new_0_ui.plist`

## 版权

资源版权归网易所有，仅作学习研究，禁止商用。
