# 光影与材质

包里没带光影和材质，`.mrpack` 只能塞 mod 和配置文件，光影材质是资源包，得你自己往里放。

装法都一样：

- 光影：放进 `.minecraft\shaderpacks\`
- 材质：放进 `.minecraft\resourcepacks\`
- 光影需要 Iris，包里已经带了（Oculus + Iris 那套），游戏里 `选项 → 视频设置 → 光影包` 选就行
- 材质在 `选项 → 资源包` 里选

没开光影之前，包里自带的优化模组（Rubidium、Oculus 等）已经让帧数好过原版。核显机器建议不开光影，或者只用下面第一个。

## 光影

| 名字 | 文件 | 适合 | 链接 |
|---|---|---|---|
| MakeUp - Ultra Fast | `MakeUp-UltraFast-9.6b.zip` | 最轻，核显能跑，画风偏干净 | [Modrinth](https://modrinth.com/shader/makeup-ultra-fast-shaders) |
| Complementary Reimagined | `ComplementaryReimagined_r5.10.1.zip` | 均衡，白天夜晚都好看，配置要求中等 | [Modrinth](https://modrinth.com/shader/complementary-reimagined) |
| Photon | `photon_v1.4.zip` | 质量高，阴影和水体好，吃显卡 | [Modrinth](https://modrinth.com/shader/photon-shader) |
| Sildur's Vibrant | `Sildur's Vibrant Shaders v2.02 Extreme.zip` | 颜色艳，喜欢原版增强风格的用这个 | [Modrinth](https://modrinth.com/shader/sildurs-vibrant-shaders) |

一句话选法：Iris Xe / MX 这类核显用 MakeUp；独显入门（GTX 1650 以上）用 Complementary；显卡好又想看风景用 Photon。

## 材质

| 名字 | 文件 | 特点 | 链接 |
|---|---|---|---|
| Faithful 32x | `Faithful 32x - 1.20.1.zip` | 原版风格 32x，最稳，跟所有 mod 画风都能搭 | [Modrinth](https://modrinth.com/resourcepack/faithful-32x) |
| Fresh Animations | `FreshAnimations_v1.11.2_1.20+.zip` | 生物动作动画，走路、攻击、吃东西都有变化 | [Modrinth](https://modrinth.com/resourcepack/fresh-animations) |
| Stay True | CurseForge 手动下载 | 16x 手绘风，偏暖，原版基础上改得克制 | [CurseForge](https://www.curseforge.com/minecraft/texture-packs/stay-true) |

注意两点：

- Faithful 32x 和 Fresh Animations 一起用没问题。Fresh Animations 只改动作，不改贴图。
- Fresh Animations 是给原版生物做的，mod 生物（冰火龙、女仆、Create 的机械）不跟着变，这是正常的。

## 当前默认

首次打开游戏是原版画面，什么光影都没开。想省事就直接玩，帧数够用；想好看按上表挑一个放进去。
