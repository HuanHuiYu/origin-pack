# 起点 Origin

1.20.1 / Forge 47.4.29 / 91 个 mod / 自带一个光影和一套动作资源包

科技主线是 Create，魔法是 Ars Nouveau、神秘学和植物魔法，冒险有冰火传说和一堆地牢，加森罗厨房管饭、女仆会炒菜，村子之间自动修路。

## 能跑吗

核显也能玩，低画质 60 帧上下。包里的光影是 ComplementaryUnbound，核显跑着会掉帧，卡就关掉。
有独显可以开，进游戏 `选项 → 视频设置 → 光影包` 直接选。
Java 17，启动器一般会自己装。

## 怎么装

### PCL2 / HMCL（推荐）

把 `mcpack-0.6.2.mrpack` 拖进启动器窗口，或者走「实例 → 导入整合包」选这个文件。等它把 mod 下完，启动。

### Prism Launcher / Modrinth App

添加实例 → 从文件导入 → 选 `mcpack-0.6.2.mrpack`。

### 手动装

1. 新建 1.20.1 Forge 47.4.29 实例
2. 打开 `docs/MODLIST.md`，按文件名把 91 个 jar 全下下来，丢进 mods 目录
3. 把 `docs` 里提到的光影丢进 shaderpacks 目录
4. 启动

## 开局有任务书

第一次进世界，左上角会出来任务书按钮（FTB Quests）。五章：生存起步 → 机械动力 → 能源存储 → 魔法 → 屠龙。

上一章没走完，下一章的任务不开。终局是冰火传说里的那头龙，前面所有东西都是在给它铺路。想跳着玩也行，任务书只是个方向。

任务书只在进存档后加载，主菜单看不到，这是正常的。

## 包里有什么

- **科技**：Create 6.0.8 加附属（机械动力附加、Copycats、中央厨房、柴油发电机、连接器、附魔工业）
- **魔法**：Ars Nouveau（主）、铁的法术（战斗）、Ars Creo（联动）、神秘学（仪式召唤）、植物魔法（花与魔力）
- **冒险**：冰火传说（龙）、YUNG's 系列地牢、Terralith 地形、Simple Swords、属性与遗物、更优战斗
- **女仆**：车万女仆 1.5.3、女仆匠魂（给她做匠魂装备）、冰火龙女同伴
- **生活**：森罗厨房（做饭）、女仆餐厅（女仆炒菜上菜）、女仆仓管（女仆整理箱子）、农夫乐事、精妙背包、传送石碑、小地图、JEI、Jade、苹果皮、拼豆
- **村庄**：Civillis（建筑多了不刷怪）、RoadWeaver（村子之间自动连路）、村庄地平线（村民住好房子）
- **生物**：Alex's Mobs 和它的怪、Fowlplay 的鸟、生灭之界，生命条显示增强
- **联动**：Ars Creo（用 Create 的机械给 Ars 供能）
- **优化/画面**：Embeddium、Oculus、ModernFix、EntityCulling、FerriteCore、ImmediatelyFast、Clumps、Entity Model Features 和 Entity Texture Features（FA 动作/眨眼资源包靠它俩）
- **资源包**：Fresh Animations 1.11.2，进游戏 `选项 → 资源包` 启用，小人会动、会眨眼

完整清单：`docs/MODLIST.md`。光影和材质：`docs/EXTRAS.md`。

## 开局建议

先别急着造机器。砍树、挖煤、找个村子要紧。

Create 第一台机器是安山岩机。水车带磨石，早期材料基本够用。
女仆得先去匠魂那边给她做一把铁剑，她才能跟着打。
冰火的龙野外很凶，没附魔别硬碰。

## 已知

- Create 6.0.8 是 1.20.1 的新主线。Steam Rails 和 Design n' Decor 还是 0.5 时代的老包，放进去会崩，已经去掉了
- 核显开光影掉帧明显，卡就按 K 关掉
- 任务书第一次进世界才出现

## 更新

- **0.6.2** 加圣龙传说、XPlus KeyHints 快捷键提示、Kaiju Calamity 怪兽浩劫；95 个
- **0.6.1** 鼠标手势换成 Inventory Profiles Next，整理和滚轮/拖拽手势一并接管，去掉 Mouse Tweaks；92 个
- **0.6.0** 任务书扩成 5 章：生存起步 → 机械动力 → 能源存储 → 魔法 → 屠龙，章与章之间有依赖；91 个
- **0.5.1** 加 Entity Model Features、Entity Texture Features 和 Fresh Animations 资源包，小人动作和眨眼；91 个
- **0.5.0** 加回神秘学和植物魔法；新增森罗厨房、女仆餐厅、女仆仓管、Civillis、RoadWeaver、村庄地平线，89 个
- **0.4.1** 精简：去掉旅行者背包（和精妙背包重复）、Corpse、神秘学、植物魔法，魔法线收敛成 Ars Nouveau + 铁的法术；补回 patchouli（龙女同伴要），79 个
- **0.3.2** 从 1.21.1 的「新模拟大都市」包里挑了 7 个能用在 1.20.1 的（Alex's Mobs、Ars Creo、Fowlplay、溢出条等），84 个
- **0.3.1** 加一个光影（ComplementaryUnbound）
- **0.3.0** 加 FTB Quests 任务书，78 个
- **0.2.1** 去掉两个跟 Create 6 不兼容的装饰 mod，补上冰火龙女，75 个
- **0.2.0** 77 个
- **0.1.0** 首批 66 个，只搭了框架

## 许可

只发 `.mrpack` 和脚本，不放 mod 本体。所有 mod 版权归各自作者。
