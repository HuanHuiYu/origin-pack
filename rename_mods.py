# -*- coding: utf-8 -*-
"""给交付目录里的 jar 加中文备注前缀。"""
import os
import sys

D = sys.argv[1] if len(sys.argv) > 1 else r"E:\永幻系统\资源\游戏\mincareft\整合包\自制\起点Origin\mods"

MAP = {
    "solcarrot": "生活调味料",
    "draconic-evolution": "龙之进化",
    "draconicevolution": "龙之进化",
    "codechickenlib": "龙之进化前置",
    "brandonscore": "龙之进化前置",
    "slashbladeresharped": "拔刀剑",
    "simpleluckyblock": "简单幸运方块",
    "heart_crystals": "心晶",
    "freecam": "自由视角",
    "saintsdragons": "圣龙传说",
    "xplus-keyhints": "KeyHints快捷键",
    "kaiju_calamity": "怪兽浩劫",
    "inventoryprofilesnext": "一键整理",
    "libipn": "一键整理前置",
    "entity_model_features": "实体模型功能",
    "entity_texture_features": "实体纹理功能",
    "embeddium": "Embeddium渲染优化",
    "oculus": "Oculus光影",
    "modernfix": "ModernFix优化",
    "ferritecore": "FerriteCore内存优化",
    "entityculling": "EntityCulling实体剔除",
    "immediatelyfast": "ImmediatelyFast渲染加速",
    "clumps": "Clumps经验合并",
    "attributefix": "属性修复",
    "jei": "JEI物品管理器",
    "jade": "Jade信息显示",
    "xaeros_minimap": "Xaero小地图",
    "xaeros_worldmap": "Xaero世界地图",
    "appleskin": "苹果皮",
    "controlling": "按键搜索",
    "sophisticatedbackpacks": "精妙背包",
    "waystones": "传送石碑",
    "torchmaster": "火炬大师",
    "createaddition": "机械动力附加",
    "copycats": "复制猫",
    "create_connected": "机械动力连接",
    "diesel": "机械动力柴油发电机",
    "create_enchantment_industry": "机械动力附魔工业",
    "create-enchantment-industry": "机械动力附魔工业",
    "create_central_kitchen": "机械动力中央厨房",
    "farmersdelight": "农夫乐事",
    "powah": "Powah能源",
    "pipez": "Pipez管道",
    "ae2": "应用能源2",
    "ars_nouveau": "新生魔艺",
    "irons_spellbooks": "铁之法术",
    "irons_lib": "铁之法术前置",
    "ars_creo": "新生魔艺机械联动",
    "occultism": "神秘学",
    "botania": "植物魔法",
    "kaleidoscopecookery": "森罗厨房",
    "maid_storage_manager": "女仆仓管",
    "maid_restaurant": "女仆餐厅",
    "civillis": "Civillis建筑防刷怪",
    "civilis_technology": "Civillis科技兼容",
    "roadweaver": "RoadWeaver道路生成",
    "villagehorizons": "村庄地平线",
    "terralith": "Terralith地形",
    "zz.jjthunder": "JJThunder地形",
    "giant_natural": "巨型景观",
    "mowziesmobs": "莫兹的生物",
    "ksyxis": "Ksyxis加载加速",
    "geophilic": "Geophilic地形",
    "streamsreflowing": "溪流瀑布",
    "tectonic": "Tectonic地形",
    "particlerain": "粒子雨",
    "respawninganimals": "生物重生",
    "lithostitched": "地形前置",
    "dungeonsarise": "Dungeons Arise地牢",
    "yungsbetterdungeons": "YUNG更好地下城",
    "yungsbettermineshafts": "YUNG更好矿井",
    "yungsbetterstrongholds": "YUNG更好要塞",
    "yungsbetterdeserttemples": "YUNG更好沙漠神殿",
    "yungsbetterwitchhuts": "YUNG更好女巫小屋",
    "yungsbetternetherfortresses": "YUNG更好地狱堡垒",
    "bettercombat": "更好的战斗",
    "simplyswords": "简单剑",
    "artifacts": "遗物",
    "iceandfire": "冰火传说",
    "citadel": "Citadel前置",
    "touhoulittlemaid": "车万女仆",
    "tconstruct": "匠魂",
    "maidsconstruct": "女仆匠魂",
    "patchouli": "帕秋莉手册",
    "new_visual_keybing": "直观按键",
    "new-visual-keybing": "直观按键",
    "spawn-": "生机遍布",
    "beadcraft": "拼豆",
    "alexsmobs": "Alex的生物",
    "fowlplay": "Fowlplay鸟类",
    "overflowingbars": "溢出条",
    "yacl": "YACL配置库",
    "architectury": "Architectury前置",
    "puzzleslib": "PuzzlesLib前置",
    "mezzconfig": "Mezz配置库",
    "searchables": "Searchables",
    "sophisticatedcore": "精妙核心",
    "balm": "Balm前置",
    "create_dragons_plus": "机械动力龙+",
    "cloth-config": "ClothConfig前置",
    "guideme": "GuideME",
    "geckolib": "GeckoLib前置",
    "modonomicon": "Modonomicon手册",
    "curios": "Curios饰品",
    "smartbrainlib": "SmartBrainLib",
    "yungsapi": "YUNG的API",
    "player-animator": "PlayerAnimator",
    "fzzy_config": "FzzyConfig",
    "simplytooltips": "简单提示",
    "mantle": "Mantle前置",
    "kotlinforforge": "Kotlin前置",
    "ftb-library": "FTB Library",
    "ftb-quests": "FTB任务书",
    "ftb-teams": "FTB队伍",
    "dragonmaid": "龙女同伴",
    "create-1.20.1": "机械动力",
    "create-": "机械动力",
    "1.20.1-maid_storage_manager": "女仆仓管",
    "createdragonsplus": "机械动力龙+",
    "new visual keybing": "直观按键",
    "appliedenergistics2": "应用能源2",
    "createdieselgenerators": "机械动力柴油发电机",
    "mezz_config": "Mezz配置库",
    "player-animation-lib": "PlayerAnimator",
    "xaerominimap": "Xaero小地图",
    "xaeroworldmap": "Xaero世界地图",
    "yet_another_config_lib": "YACL配置库",
}

pairs = sorted(MAP.items(), key=lambda kv: -len(kv[0]))

renamed = skipped = 0
for name in sorted(os.listdir(D)):
    if not name.lower().endswith(".jar"):
        continue
    if name.startswith("["):
        skipped += 1
        continue
    low = name.lower()
    cn = None
    for k, v in pairs:
        if low.startswith(k):
            cn = v
            break
    if not cn:
        print("NO MAPPING:", name)
        continue
    newname = f"[{cn}] {name}"
    os.rename(os.path.join(D, name), os.path.join(D, newname))
    renamed += 1

print(f"renamed={renamed} skipped(already)={skipped}")
print("total:", len([n for n in os.listdir(D) if n.lower().endswith('.jar')]))
