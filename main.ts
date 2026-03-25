player.onTravelled(SWIM_WATER, function () {
    mobs.applyEffect(POISON, mobs.target(NEAREST_PLAYER), 10, 1)
    mobs.applyEffect(SLOWNESS, mobs.target(NEAREST_PLAYER), 10, 1)
    mobs.applyEffect(WITHER, mobs.target(NEAREST_PLAYER), 10, 1)
    mobs.applyEffect(NAUSEA, mobs.target(NEAREST_PLAYER), 10, 1)
})
player.onChat("e2", function () {
    player.execute(
    "clear"
    )
    mobs.give(
    mobs.target(NEAREST_PLAYER),
    BOAT,
    1
    )
    gameplay.title(mobs.target(NEAREST_PLAYER), "Cruza el rio envenenado", "utiliza el bote")
})
player.onChat("e3", function () {
    gameplay.title(mobs.target(NEAREST_PLAYER), "Construye un portal al inframundo", "enciéndelo con el mechero")
    mobs.give(
    mobs.target(NEAREST_PLAYER),
    OBSIDIAN,
    20
    )
    mobs.give(
    mobs.target(NEAREST_PLAYER),
    FLINT_AND_STEEL,
    1
    )
})
player.onChat("t1", function () {
    builder.teleportTo(pos(0, 0, -3))
    builder.mark()
    builder.shift(-20, 2, -20)
    builder.line(POLISHED_ANDESITE)
})
mobs.onMobKilled(mobs.monster(PIGLIN), function () {
    mobs.give(
    mobs.target(NEAREST_PLAYER),
    NETHERITE_PICKAXE,
    1
    )
    gameplay.title(mobs.target(NEAREST_PLAYER), "Destruye el muro", "con el pico")
})
player.onChat("e1", function () {
    gameplay.title(mobs.target(NEAREST_PLAYER), "Etapa 1", "Derrota al enemigo")
    mobs.give(
    mobs.target(NEAREST_PLAYER),
    NETHERITE_SWORD,
    1
    )
    mobs.spawn(mobs.monster(PIGLIN), pos(0, 0, -5))
})
loops.forever(function () {
    if (blocks.testForBlock(NETHER_WART_BLOCK, pos(0, -1, 0))) {
        gameplay.title(mobs.target(NEAREST_PLAYER), "Ve al otro lado del muro", "Usa la escalera")
        mobs.give(
        mobs.target(NEAREST_PLAYER),
        LADDER,
        10
        )
        loops.pause(100000)
    }
})
player.onChat("start", function () {
    gameplay.setGameMode(
    CREATIVE,
    mobs.target(NEAREST_PLAYER)
    )
    gameplay.setDifficulty(NORMAL)
    loops.pause(1000)
    blocks.fill(
    CRACKED_NETHER_BRICKS,
    pos(-20, -1, -59),
    pos(20, -1, 1),
    FillOperation.Replace
    )
    // linia bloków na zewnątrz która będzie aktywować zadanie
    blocks.fill(
    NETHER_WART_BLOCK,
    pos(-20, -4, -33),
    pos(20, -1, -30),
    FillOperation.Replace
    )
    // rzeka lavy
    blocks.fill(
    WATER,
    pos(-19, -3, -21),
    pos(19, -1, -29),
    FillOperation.Replace
    )
    // rzeka lavy
    blocks.fill(
    BEACON,
    pos(-39, -3, -21),
    pos(39, -3, -29),
    FillOperation.Replace
    )
    // linia bloków na zewnątrz która będzie aktywować zadanie
    blocks.fill(
    SOUL_SAND,
    pos(-19, -1, -18),
    pos(19, 5, -18),
    FillOperation.Replace
    )
    // linia bloków na zewnątrz która będzie aktywować zadanie
    blocks.fill(
    OBSIDIAN,
    pos(-19, -1, -33),
    pos(19, 5, -33),
    FillOperation.Replace
    )
    builder.teleportTo(pos(0, 0, 0))
    builder.move(BACK, 1)
    builder.move(RIGHT, 20)
    builder.mark()
    for (let index = 0; index < 2; index++) {
        builder.move(FORWARD, 60)
        builder.turn(LEFT_TURN)
        builder.move(FORWARD, 40)
        builder.turn(LEFT_TURN)
    }
    builder.raiseWall(RED_NETHER_BRICK, 20)
})
