
# Projekt naszej jaskini

def on_on_chat():
    blocks.fill(SNOW,world(-40, -61, -90),world(40, -58, 10),FillOperation.HOLLOW)
    blocks.fill(AIR,world(-39, -60, -89),world(39, -58, 9),FillOperation.REPLACE)
    # śnieżna zaspa przykrywająca jaskinie
    blocks.fill(SNOW,world(-40, -60, -11),world(40, -55, 15),FillOperation.HOLLOW)
    # Podłoże jaskini
    blocks.fill(PACKED_ICE,world(-10, -61, -10),world(10, -55, 10),FillOperation.HOLLOW)
    # Pokrywamy dach
    blocks.fill(SEA_LANTERN,world(-10, -55, -10),world(10, -55, 10),FillOperation.HOLLOW)
    # Szklana ściana
    blocks.fill(GLASS,world(-9, -60, -10),world(9, -57, -10),FillOperation.REPLACE)
    # Miejsce na podłodze aktywujące zadanie
    blocks.fill(WOOL,world(-9, -61, -2),world(9, -61, -5),FillOperation.REPLACE)
    # linia bloków na zewnątrz która będzie aktywować zadanie
    blocks.fill(OBSIDIAN,world(-39, -62, -17),world(39, -61, -25),FillOperation.HOLLOW)
    # linia bloków na zewnątrz która będzie aktywować zadanie z wiedźmą
    blocks.fill(BRICKS,world(-39, -61, -26),world(39, -61, -27),FillOperation.REPLACE)
    # rzeka lavy
    blocks.fill(LAVA,world(-38, -62, -18),world(38, -61, -25),FillOperation.REPLACE)

    ustawienia_gry()
   
player.on_chat("start", on_on_chat)



# Początkowe ustawienia gry
def ustawienia_gry():
    # teleportujemy gracza na pozycję startową
    player.teleport(world(0, -60, 9))
    # ustawiamy poziom trudności, porę dnia,tryb gry
    gameplay.time_set(gameplay.time(DAY))
    gameplay.set_difficulty(NORMAL)
    gameplay.set_game_mode(SURVIVAL, mobs.target(NEAREST_PLAYER))
    # teleportujemy agenta do gracza
    agent.teleport_to_player()
    # Dajemy graczowi wyposarzenie na start
    mobs.give(mobs.target(NEAREST_PLAYER), DIAMOND_SWORD, 1)
    mobs.give(mobs.target(NEAREST_PLAYER), DIAMOND_CHESTPLATE, 1)
    mobs.give(mobs.target(NEAREST_PLAYER), DIAMOND_HELMET, 1)
    mobs.give(mobs.target(NEAREST_PLAYER), DIAMOND_LEGGINGS, 1)
    # wprowadzamy do naszych ustawień funkcję którą zaraz napiszemy dotyczącą przeciwników w jaskini
    niedzwiedzie_nietoperze()
    gameplay.title(mobs.target(NEAREST_PLAYER),"Gra rozpoczęta!","pomóż nam ocalić lodową krainę przed złą wiedzmą")
    loops.pause(2000)


# dodajemy przeciwników w jaskini
def niedzwiedzie_nietoperze():
    for index in range(2):
        mobs.spawn(POLAR_BEAR, world(0, -60, -5))
        loops.pause(2000)
        mobs.spawn(BAT, world(0, -60, -5))




# Teleportujemy agenta poza jaskinię po rozbiciu szklanej ściany
def on_block_broken_glass():
    agent.teleport(world(-1, -60, -14), WEST)
blocks.on_block_broken(GLASS, on_block_broken_glass)


# Poniżej znajdują się trzy bliźniaczo podobne kody można po napisaniu jednego skopiować dwa pozostałe i zmienić tylko komunikat oraz potrzebne przedmioty

# komunikat gdy gracz stanie na wełnie
def gracz_na_wool():
 
    gracz = mobs.target(NEAREST_PLAYER)
    pozycja_gracza = player.position()
    pozycja_pod_graczem = positions.add(pozycja_gracza, pos(0, -1, 0))
    if blocks.test_for_block(WOOL, pozycja_pod_graczem):
        mobs.give(mobs.target(NEAREST_PLAYER), DIAMOND_PICKAXE, 1)
        loops.pause(500)
        blocks.fill(ICE,world(-9, -61, -2),world(9, -61, -5),FillOperation.REPLACE)
        gameplay.title(mobs.target(NEAREST_PLAYER),"Zniszcz szklaną ścianę","wydostań się z jaskini")

# komunikat gdy gracz stanie na obsydianie
def gracz_na_obsydian():
 
    gracz2 = mobs.target(NEAREST_PLAYER)
    pozycja_gracza2 = player.position()
    pozycja_pod_graczem2 = positions.add(pozycja_gracza2, pos(0, -1, 0))
    if blocks.test_for_block(OBSIDIAN, pozycja_pod_graczem2):
        gameplay.title(mobs.target(NEAREST_PLAYER),"Wybuduj most","użyj do tego agenta")


# komunikat gdy gracz stanie na kamieniu
def gracz_na_bricks():

    gracz22 = mobs.target(NEAREST_PLAYER)
    pozycja_gracza22 = player.position()
    pozycja_pod_graczem22 = positions.add(pozycja_gracza22, pos(0, -1, 0))
    if blocks.test_for_block(BRICKS, pozycja_pod_graczem22):
        gameplay.title(mobs.target(NEAREST_PLAYER),"Pokonaj Wiedzmę","odkryj tajemnicę śniegu")
        loops.pause(1000)
        gameplay.time_set(gameplay.time(NIGHT))
        mobs.spawn(mobs.monster(WITCH), world(1, -60, -32))
        loops.pause(500)
        blocks.fill(SNOW,world(-39, -61, -26),world(39, -61, -27),FillOperation.REPLACE)



# sprawdzamy pozycję gracza na danym bloku by wyświetlić komunikat
def on_run_in_background():
    while True:
        gracz_na_wool()
        gracz_na_obsydian()
        gracz_na_bricks()
        loops.pause(1000)
loops.run_in_background(on_run_in_background)



# Ustawianie mapy po zabiciu lodowej wiedźmy

def on_mob_killed():
    gameplay.set_weather(CLEAR)
    gameplay.title(mobs.target(NEAREST_PLAYER),"Udało Ci się","Ocaliłeś mroźną krainę")
    loops.pause(1000)
    gameplay.set_difficulty(PEACEFUL)
    gameplay.time_set(gameplay.time(DAY))
mobs.on_mob_killed(mobs.monster(WITCH), on_mob_killed)





# przykładowy kod dla agenta budującego most (Uczniowie wykonują go bez pomocy trenera)

def on_on_chat2():
    agent.set_slot(1)
    agent.set_item(POLISHED_ANDESITE, 10, 1)
    agent.teleport(world(1, -60, -17), NORTH)
    for index2 in range(8):
        agent.move(FORWARD, 1)
        agent.place(DOWN)
player.on_chat("buduj", on_on_chat2)

# teleport na start po śmierci gracza
def on_died():
    player.teleport(world(0, -60, 9))
player.on_died(on_died)



