# -*- coding: utf-8 -*-
"""生成第 2-5 章任务书 snbt（机械动力 / 能源存储 / 魔法 / 屠龙）。"""
import os

OUT = r"E:\GAME\MC-Pack\overrides\config\ftbquests\quests\chapters"
os.makedirs(OUT, exist_ok=True)


def quest(qid, title, subtitle, desc, icon, item, count, deps, reward_item, reward_count, x, y):
    dep_block = ""
    if deps:
        dep_block = "\t\t\tdependencies: [\n" + "".join(
            '\t\t\t\t"%s"\n' % d for d in deps
        ) + "\t\t\t]\n"
    desc_block = "".join('\t\t\t\t"%s"\n' % line for line in desc)
    return (
        "\t\t{\n"
        + dep_block
        + "\t\t\tdescription: [\n" + desc_block + "\t\t\t]\n"
        + '\t\t\ticon: "%s"\n' % icon
        + '\t\t\tid: "%s"\n' % qid
        + "\t\t\trewards: [{\n"
        + "\t\t\t\tcount: %d\n" % reward_count
        + '\t\t\t\tid: "31%s"\n' % qid[2:]
        + '\t\t\t\titem: "%s"\n' % reward_item
        + '\t\t\t\ttype: "item"\n'
        + "\t\t\t}]\n"
        + '\t\t\tsubtitle: "%s"\n' % subtitle
        + "\t\t\ttasks: [{\n"
        + "\t\t\t\tcount: %d\n" % count
        + '\t\t\t\tid: "21%s"\n' % qid[2:]
        + '\t\t\t\titem: "%s"\n' % item
        + '\t\t\t\ttype: "item"\n'
        + "\t\t\t}]\n"
        + '\t\t\ttitle: "%s"\n' % title
        + "\t\t\tx: %.1fd\n" % x
        + "\t\t\ty: %.1fd\n" % y
        + "\t\t}"
    )


def chapter(cid, icon, order, quests):
    return (
        "{\n"
        "\tdefault_hide_dependency_lines: false\n"
        '\tdefault_quest_shape: ""\n'
        '\tfilename: "%s"\n'
        '\tgroup: ""\n'
        '\ticon: "%s"\n'
        '\tid: "%s"\n'
        "\torder_index: %d\n"
        "\tquest_links: [ ]\n"
        "\tquests: [\n"
        "%s\n"
        "\t]\n"
        "}\n"
    ) % (cid, icon, cid, order, "\n".join(quests))


# ============ 第 2 章 机械动力 ============
c2 = [
    quest("1100000000000001", "水车", "先把水车转起来",
          ["一排木板加个轮子，扔进流动的水里就转。", "转起来就有动力，后面所有机器都靠它。"],
          "create:water_wheel", "create:water_wheel", 1,
          ["1000000000000007"], "minecraft:iron_ingot", 4, 0, 0),
    quest("1100000000000002", "传动轴", "把力送出去",
          ["水车的动力不会自己跑，要拿轴接。", "齿轮箱能拐弯，一根不够就两根。"],
          "create:shaft", "create:shaft", 8,
          ["1100000000000001"], "create:gearbox", 2, 1, 0),
    quest("1100000000000003", "石磨", "第一台不用人管的机器",
          ["石头磨盘，东西放上去自己磨。", "磨小麦、磨矿物，手不用一直按着。"],
          "create:millstone", "create:millstone", 1,
          ["1100000000000002"], "minecraft:bread", 4, 2, 0),
    quest("1100000000000004", "压板机", "板子压出来",
          ["铁板、金板、纸，都从这压。", "机械臂和装配台要用。"],
          "create:mechanical_press", "create:mechanical_press", 1,
          ["1100000000000002"], "create:iron_sheet", 4, 3, 0),
    quest("1100000000000005", "搅拌器", "混料",
          ["几样东西倒进锅，搅成一锅。", "合金、染料、还有一些只有它能做的东西。"],
          "create:mechanical_mixer", "create:mechanical_mixer", 1,
          ["1100000000000004"], "create:andesite_alloy", 8, 4, 0),
    quest("1100000000000006", "传送带", "东西自己走",
          ["放上去，它自己往前跑。", "不用再一趟一趟搬箱子。"],
          "create:conveyor_belt", "create:conveyor_belt", 8,
          ["1100000000000005"], "create:belt_connector", 4, 5, 0),
    quest("1100000000000007", "机械臂", "会伸手的胳膊",
          ["接在传送带旁边，自己抓东西放东西。", "有了它，传送带才算真的动起来。"],
          "create:mechanical_arm", "create:mechanical_arm", 1,
          ["1100000000000006"], "create:brass_ingot", 4, 6, 0),
    quest("1100000000000008", "自动农场", "饭不用自己种了",
          ["收割机配犁，种下去自己长，熟了它收。", "放在田边就行，不用管。"],
          "create:mechanical_harvester", "create:mechanical_harvester", 1,
          ["1100000000000007"], "minecraft:wheat", 16, 7, 0),
    quest("1100000000000009", "装配台", "整条线自己跑",
          ["九个格子自动合成。", "把所有机器串起来，人只需要在终点收东西。"],
          "create:mechanical_crafter", "create:mechanical_crafter", 1,
          ["1100000000000008"], "minecraft:diamond", 4, 8, 0),
]

# ============ 第 3 章 能源存储 ============
c3 = [
    quest("1200000000000001", "发电", "电从哪来",
          ["炉子里烧东西，电就从屁股后面出来。", "一根线接出去，机器就活了。"],
          "powah:furnator_basic", "powah:furnator_basic", 1,
          ["1100000000000009"], "minecraft:redstone", 8, 0, 0),
    quest("1200000000000002", "能源柜", "把电存起来",
          ["白天发的电用不完，晚上没火也能用。", "越大越能存，一开始这个够了。"],
          "powah:energy_cell_basic", "powah:energy_cell_basic", 1,
          ["1200000000000001"], "minecraft:iron_block", 2, 1, 0),
    quest("1200000000000003", "AE2 能量接收器", "AE2 的门口",
          ["AE2 不认普通电线，得有个专门收电的门口。", "先有它，控制器才能通电。"],
          "ae2:energy_acceptor", "ae2:energy_acceptor", 1,
          ["1200000000000002"], "ae2:quartz_glass", 8, 2, 0),
    quest("1200000000000004", "AE2 控制器", "整个网络的心脏",
          ["一个就够，插上去所有东西都认它。", "没有它，后面的硬盘和终端都用不了。"],
          "ae2:controller", "ae2:controller", 1,
          ["1200000000000003"], "ae2:fluix_glass_cable", 8, 3, 0),
    quest("1200000000000005", "存储驱动器", "硬盘插槽",
          ["一个驱动器能插十块存储元件。", "东西全塞进去，家不用再摆一墙箱子。"],
          "ae2:drive", "ae2:drive", 1,
          ["1200000000000004"], "ae2:cell_component_1k", 2, 4, 0),
    quest("1200000000000006", "1K 存储元件", "一格一千个",
          ["一格一千个，够装一段时间的家当。", "装满就换大的，2K、4K、16K。"],
          "ae2:item_storage_cell_1k", "ae2:item_storage_cell_1k", 1,
          ["1200000000000005"], "ae2:item_storage_cell_4k", 1, 5, 0),
    quest("1200000000000007", "AE2 终端", "打开就能看见所有东西",
          ["像一个大箱子，里面是你全部的家当。", "拿、放、找，一个界面。"],
          "ae2:terminal", "ae2:terminal", 1,
          ["1200000000000006"], "minecraft:diamond", 4, 6, 0),
    quest("1200000000000008", "合成单元", "自动合成的地基",
          ["自动合成要一堆方块堆起来，这是最小的一套。", "多堆几个，合成速度才跟得上。"],
          "ae2:crafting_unit", "ae2:crafting_unit", 2,
          ["1200000000000007"], "ae2:calculation_processor", 4, 7, 0),
    quest("1200000000000009", "样板供应器", "告诉网络怎么合",
          ["把配方的样板塞进去，网络就知道怎么自己合。", "这是自动化的最后一环。"],
          "ae2:pattern_provider", "ae2:pattern_provider", 1,
          ["1200000000000008"], "minecraft:netherite_ingot", 1, 8, 0),
]

# ============ 第 4 章 魔法 ============
c4 = [
    quest("1300000000000001", "符能罐", "魔法也有电",
          ["魔法用的能量叫符能，得拿罐子装。", "罐子放在法术旁边，法术就充得快。"],
          "ars_nouveau:source_jar", "ars_nouveau:source_jar", 1,
          ["1200000000000009"], "minecraft:gold_ingot", 4, 0, 0),
    quest("1300000000000002", "附魔装置", "自己造法术",
          ["原版附魔台是拿经验换的，这个是拿东西拼的。", "拼出来的东西，自己定效果。"],
          "ars_nouveau:enchanting_apparatus", "ars_nouveau:enchanting_apparatus", 1,
          ["1300000000000001"], "minecraft:diamond", 2, 1, 0),
    quest("1300000000000003", "初级法术书", "正式是个法师了",
          ["拿到它，你就能记第一个法术。", "水系、火系、召唤，自己挑。"],
          "ars_nouveau:novice_spell_book", "ars_nouveau:novice_spell_book", 1,
          ["1300000000000002"], "minecraft:book", 4, 2, 0),
    quest("1300000000000004", "花肥", "植物魔法的第一步",
          ["拿骨粉和染料调，调完撒在花上。", "花会慢慢给你东西。"],
          "botania:floral_fertilizer", "botania:floral_fertilizer", 8,
          ["1300000000000003"], "botania:petal", 8, 3, 0),
    quest("1300000000000005", "魔力池", "花生成魔力",
          ["花在池子边上长，魔力往池子里攒。", "攒够了，才能做更高级的花和道具。"],
          "botania:mana_pool", "botania:mana_pool", 1,
          ["1300000000000004"], "botania:mana_diamond", 1, 4, 0),
    quest("1300000000000006", "纯白雏菊", "会给你东西的花",
          ["把普通花变成另一种花。", "变成什么看运气，但都是有用的。"],
          "botania:pure_daisy", "botania:pure_daisy", 1,
          ["1300000000000005"], "minecraft:diamond_block", 1, 5, 0),
]

# ============ 第 5 章 屠龙 ============
c5 = [
    quest("1400000000000001", "附魔台", "开始为打龙做准备",
          ["前面所有东西都是准备，从这里开始，要打龙了。", "先让手上的装备变强。"],
          "minecraft:enchanting_table", "minecraft:enchanting_table", 1,
          ["1300000000000006"], "minecraft:experience_bottle", 8, 0, 0),
    quest("1400000000000002", "书架", "高级附魔的门槛",
          ["附魔台旁边围书架，附魔等级才上得去。", "六个起步，摆满更好。"],
          "minecraft:bookshelf", "minecraft:bookshelf", 6,
          ["1400000000000001"], "minecraft:lapis_lazuli", 8, 1, 0),
    quest("1400000000000003", "下界合金锭", "龙打人疼",
          ["钻石装备再升一级，抗揍一点。", "下界挖远古残骸，四个加一锭金。"],
          "minecraft:netherite_ingot", "minecraft:netherite_ingot", 1,
          ["1400000000000002"], "minecraft:diamond", 4, 2, 0),
    quest("1400000000000004", "附魔金苹果", "打龙前吃一个",
          ["抗火、抗打、回血。", "看到龙之前就吃，别等它先动手。"],
          "minecraft:enchanted_golden_apple", "minecraft:enchanted_golden_apple", 1,
          ["1400000000000003"], "minecraft:golden_apple", 4, 3, 0),
    quest("1400000000000005", "龙鳞", "红龙在你家门口",
          ["冰火传说里的龙，会飞，会喷火，皮很硬。", "它死，你留下一层鳞。"],
          "iceandfire:dragonscales_red", "iceandfire:dragonscales_red", 4,
          ["1400000000000004"], "minecraft:enchanted_golden_apple", 2, 4, 0),
    quest("1400000000000006", "终局", "这条龙，你必须杀",
          ["十六片红龙鳞。", "这片大陆上，没有比它更硬的壳了。"],
          "iceandfire:dragonscales_red", "iceandfire:dragonscales_red", 16,
          ["1400000000000005"], "minecraft:diamond_block", 4, 5, 0),
]

chapters = [
    ("0000000000000002", "create:cogwheel", 1, c2),
    ("0000000000000003", "ae2:controller", 2, c3),
    ("0000000000000004", "ars_nouveau:novice_spell_book", 3, c4),
    ("0000000000000005", "iceandfire:dragonscales_red", 4, c5),
]

for cid, icon, order, qs in chapters:
    path = os.path.join(OUT, cid + ".snbt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(chapter(cid, icon, order, qs))
    print("wrote", path, len(qs), "quests")
