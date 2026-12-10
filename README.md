<<<<<<< HEAD
# 起点 Origin

1.20.1 / Forge 47.4.29 / 187 个 mod / 自带一个光影和一套动作包

科技主线是 Create，魔法是 Ars Nouveau 加植物魔法，冒险有冰火传说、圣龙传说、怪兽浩劫和一串地牢，地形是 Terralith + Tectonic + JJThunder 叠出来的大世界。外加一个会打铁的女仆。

## 能跑吗

核显也能玩，低画质 60 帧上下。包里的光影是 ComplementaryUnbound，核显跑着会掉帧，卡就关掉。
有独显可以开，进游戏 `选项 → 视频设置 → 光影包` 直接选。
Java 17，启动器一般会自己装。

## 怎么装

### PCL2 / HMCL（推荐）

把 `mcpack-0.1.0.mrpack` 拖进启动器窗口，或者走「实例 → 导入整合包」选这个文件。等它把 mod 下完，启动。

### Prism Launcher / Modrinth App

添加实例 → 从文件导入 → 选 `mcpack-0.1.0.mrpack`。

### 手动装

1. 新建 1.20.1 Forge 47.4.29 实例
2. 打开 `docs/MODLIST.md`，按文件名把 187 个 jar 全下下来，丢进 mods 目录
3. 把 `docs/EXTRAS.md` 里的光影和资源包丢进对应目录
4. 启动

## 开局有任务书

第一次进世界，左上角会出来任务书按钮（FTB Quests）。九个任务，从砍树到一块蛋糕，做完差不多就知道这包该干什么了。

任务书只在进存档后加载，主菜单看不到，这是正常的。

## 包里有什么

- **科技**：Create 6.0.8 加附属（机械动力附加、Copycats、中央厨房、柴油发电机、连接器、附魔工业）
- **魔法**：Ars Nouveau、神秘学、植物魔法、铁的法术与法术
- **冒险**：冰火传说（龙）、圣龙传说、怪兽浩劫（泰坦 boss）、莫兹的生物（钢铁骑士等）、龙之进化、拔刀剑、YUNG's 系列地牢、Simple Swords、属性与遗物、更优战斗
- **地形**：Terralith、Tectonic、Geophilic、JJThunder To The Max、巨型景观、溪流瀑布、粒子雨、生物重生
- **女仆**：车万女仆 1.5.3、女仆匠魂（给她做匠魂装备）、冰火龙女同伴
- **生活**：农夫乐事、精妙背包、传送石碑、小地图、JEI、Jade、苹果皮、拼豆、简单幸运方块、生活调味料·胡萝卜版（吃没吃过的食物涨血上限）、一键整理（Inventory Profiles Next，自带鼠标手势）
- **生物**：Alex's Mobs 和它的怪、Fowlplay 的鸟、生灭之界、生命条显示增强
- **联动**：Ars Creo（用 Create 的机械给 Ars 供能）
- **优化**：Embeddium、Oculus、ModernFix、Ksyxis、EntityCulling、FerriteCore、ImmediatelyFast、Clumps、EMF/ETF（配 FreshAnimations 动作包）
- **画面**：FreshAnimations 动作包（在资源包里手动启用）

完整清单：`docs/MODLIST.md`。光影和资源包：`docs/EXTRAS.md`。

## 开局建议

先别急着造机器。砍树、挖煤、找个村子要紧。

Create 第一台机器是安山岩机。水车带磨石，早期材料基本够用。
女仆得先去匠魂那边给她做一把铁剑，她才能跟着打。
冰火的龙野外很凶，没附魔别硬碰。圣龙和怪兽浩劫都是后期的事，前期绕开。

## 已知

- 地形模组装得多，第一次进世界生成会慢一些，正常
- Steam Rails 和 Design n' Decor 跟 Create 6 不兼容，没装
- 核显开光影掉帧明显，卡就按 K 关掉
- 任务书第一次进世界才出现
- FA 动作包默认没开，要进 `选项 → 资源包` 手动启用

## 更新

- **0.8.0** 按「能加就加」补天境、深入天境、暮色森林、超多生物群系、乐事与生活饰品，153 个
- **0.7.1** 心晶换掉，改用生活调味料·胡萝卜版（吃新食物涨血上限）
- **0.7.0** 加龙之进化（配 CodeChicken Lib、Brandons Core）、拔刀剑、简单幸运方块、心晶、自由视角，112 个
- **0.6.4** 加莫兹的生物、JJThunder 地形、Tectonic、Geophilic、溪流瀑布、巨型景观、粒子雨、Ksyxis，补上地形前置 lithostitched，105 个
- **0.6.3** 加地形扩展和生物重生，104 个（中间版）
- **0.6.2** 加圣龙传说、KeyHints、怪兽浩劫，95 个
- **0.6.1** 一键整理（Inventory Profiles Next）替掉 Mouse Tweaks，92 个
- **0.6.0** 去掉 Create 6 下会崩的 Steam Rails 和 Design n' Decor
- **0.5.1** 加 EMF/ETF 和 FreshAnimations 动作包，91 个
- **0.5.0** 加村民/村庄/远征模组，89 个
- **0.4.1** 补回 patchouli（龙女同伴的前置），79 个
- **0.4.0** 精简：去掉旅行者背包、Corpse、神秘学、植物魔法，78 个
- **0.3.2** 从 1.21.1 的「新模拟大都市」包里挑了 7 个能用在 1.20.1 的，84 个
- **0.3.1** 加一个光影（ComplementaryUnbound）
- **0.3.0** 加 FTB Quests 任务书，78 个
- **0.2.1** 去掉两个跟 Create 6 不兼容的装饰 mod，补上冰火龙女，75 个
- **0.2.0** 77 个
- **0.1.0** 首批 66 个，只搭了框架

## 许可

只发 `.mrpack` 和脚本，不放 mod 本体。所有 mod 版权归各自作者。
=======
# 起点 Origin

1.20.1 / Forge 47.4.29 / 89 个 mod / 自带一个光影

科技主线是 Create，魔法是 Ars Nouveau、神秘学和植物魔法，冒险有冰火传说和一堆地牢，加森罗厨房管饭、女仆会炒菜，村子之间自动修路。

## 能跑吗

核显也能玩，低画质 60 帧上下。包里的光影是 ComplementaryUnbound，核显跑着会掉帧，卡就关掉。
有独显可以开，进游戏 `选项 → 视频设置 → 光影包` 直接选。
Java 17，启动器一般会自己装。

## 怎么装

### PCL2 / HMCL（推荐）

把 `mcpack-0.5.0.mrpack` 拖进启动器窗口，或者走「实例 → 导入整合包」选这个文件。等它把 mod 下完，启动。

### Prism Launcher / Modrinth App

添加实例 → 从文件导入 → 选 `mcpack-0.5.0.mrpack`。

### 手动装

1. 新建 1.20.1 Forge 47.4.29 实例
2. 打开 `docs/MODLIST.md`，按文件名把 89 个 jar 全下下来，丢进 mods 目录
3. 把 `docs` 里提到的光影丢进 shaderpacks 目录
4. 启动

## 开局有任务书

第一次进世界，左上角会出来任务书按钮（FTB Quests）。八个任务，从砍树到一块蛋糕，做完差不多就知道这包该干什么了。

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
- **优化**：Embeddium、Oculus、ModernFix、EntityCulling、FerriteCore、ImmediatelyFast、Clumps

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
>>>>>>> 7b23136 (0.5.0: 89 mods - restore occultism/botania, add cookery, maid restaurant/storage, civillis, roadweaver, village horizons)
