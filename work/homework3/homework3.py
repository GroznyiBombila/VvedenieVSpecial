import random


LEVEL = [
    "############",
    "#....#..^..#",
    "#.##.#.###.#",
    "#P$#.^.#$..#",
    "####.###.###",
    "#K....P#.DE#",
    "############",
]


RADIUS = 1
CHASE = 4

MOVES = {
    "w": (0, -1), "ц": (0, -1),
    "s": (0, 1),  "ы": (0, 1),
    "a": (-1, 0), "ф": (-1, 0),
    "d": (1, 0),  "в": (1, 0),
}

RU = {"й": "q", "ш": "i", "ч": "x", "щ": "o", "к": "r", "а": "f", "г": "u"}

LOOT = [
    {"name": "меч", "damage": 3},
    {"name": "кинжал", "damage": 2},
    {"name": "лук", "damage": 2},
    {"name": "щит", "damage": 0},
    {"name": "золото", "damage": 0},
    {"name": "зелье", "damage": 0},
]

KEY = {"name": "ключ", "damage": 0}


class Player:
    def __init__(self, pos):
        self.pos = pos
        self.hp = 5
        self.bag = []


def make_field(level):
    return [list(row) for row in level]


def is_near(pos, x, y):
    px, py = pos
    return abs(x - px) <= RADIUS and abs(y - py) <= RADIUS


def remember(field, pos, seen):
    for y in range(len(field)):
        for x in range(len(field[y])):
            if is_near(pos, x, y) and (x, y) not in seen:
                seen.append((x, y))


def draw(field, pos, monster, seen, fog=True):
    px, py = pos
    for y in range(len(field)):
        line = ""
        for x in range(len(field[y])):
            if x == px and y == py:
                line += "@"
            elif fog and (x, y) not in seen:
                line += "*"
            elif (x, y) == monster and (not fog or is_near(pos, x, y)):
                line += "M"
            elif fog and field[y][x] == "^":
                line += "."
            else:
                line += field[y][x]
        print(line)


def has_item(bag, name):
    return name in [item["name"] for item in bag]


def remove_item(bag, name):
    names = [item["name"] for item in bag]
    if name in names:
        item = bag[names.index(name)]
        bag.remove(item)
        return item
    return None


def power(bag):
    return max([1] + [item["damage"] for item in bag])


def move(field, pos, key, bag):
    dx, dy = MOVES[key]
    x, y = pos
    new_x = x + dx
    new_y = y + dy
    if field[new_y][new_x] == "#":
        print("Бум! Стена.")
        return pos
    if field[new_y][new_x] == "D":
        if not has_item(bag, "ключ"):
            print("Дверь заперта. Нужен ключ.")
            return pos
        remove_item(bag, "ключ")
        field[new_y][new_x] = "."
        print("Ключ подошёл! Дверь открыта.")
    return (new_x, new_y)


def open_chest(field, pos, bag):
    x, y = pos
    count = random.randint(1, 2)
    things = [dict(random.choice(LOOT)) for _ in range(count)]
    bag.extend(things)
    field[y][x] = "."
    print("Открыл сундук:", ", ".join([thing["name"] for thing in things]))


def open_key_chest(field, pos, bag):
    x, y = pos
    bag.append(dict(KEY))
    field[y][x] = "."
    print("В сундуке лежит ключ!")


def teleport(field, pos):
    ends = [
        (x, y)
        for y in range(len(field))
        for x in range(len(field[y]))
        if field[y][x] == "P" and (x, y) != pos
    ]
    print("Портал перенёс тебя!")
    return random.choice(ends)


def random_floor(field, pos):
    return random.choice([
        (x, y)
        for y in range(len(field))
        for x in range(len(field[y]))
        if field[y][x] == "." and (x, y) != pos
    ])


def wander(field, monster):
    x, y = monster
    options = []
    for dx, dy in [(0, -1), (0, 1), (-1, 0), (1, 0)]:
        if field[y + dy][x + dx] not in "#D":
            options.append((x + dx, y + dy))
    return random.choice(options)


def chase(field, monster, pos):
    x, y = monster
    px, py = pos
    steps = []
    if px > x:
        steps.append((1, 0))
    if px < x:
        steps.append((-1, 0))
    if py > y:
        steps.append((0, 1))
    if py < y:
        steps.append((0, -1))
    if abs(px - x) < abs(py - y):
        steps.reverse()
    for dx, dy in steps:
        if field[y + dy][x + dx] not in "#D":
            return (x + dx, y + dy)
    return monster


def move_monster(field, monster, pos):
    x, y = monster
    px, py = pos
    if abs(px - x) + abs(py - y) <= CHASE:
        new_monster = chase(field, monster, pos)
        if new_monster != monster:
            return new_monster
    return wander(field, monster)


def by_name(item):
    return item["name"]


def show_bag(bag):
    if not bag:
        print("Сумка пуста")
        return
    for number in range(len(bag)):
        print(number + 1, bag[number]["name"], "урон:", bag[number]["damage"])
    names = [item["name"] for item in bag]
    counts = {name: names.count(name) for name in sorted(set(names))}
    print(", ".join(f"{name} x{count}" for name, count in counts.items()))


def drop_item(bag):
    if not bag:
        print("Сумка пуста")
        return
    show_bag(bag)
    answer = input("Номер или название предмета: ").lower()
    if answer.isdigit() and 0 < int(answer) <= len(bag):
        item = bag.pop(int(answer) - 1)
    else:
        item = remove_item(bag, answer)
    if item is None:
        print("Нет такого предмета")
    else:
        print("Выбросил:", item["name"])


def find_item(bag):
    name = input("Что ищем: ").lower()
    names = [item["name"] for item in bag]
    if name in names:
        print("Есть, первый номер:", names.index(name) + 1)
    else:
        print("Такого нет")


def upgrade_item(bag):
    if not bag:
        print("Сумка пуста")
        return
    show_bag(bag)
    answer = input("Номер предмета для заточки: ")
    if not answer.isdigit() or not 0 < int(answer) <= len(bag):
        print("Нет такого номера")
        return
    item = bag[int(answer) - 1]
    if item["damage"] == 0:
        print("Это не оружие")
        return
    if not has_item(bag, "золото"):
        print("Для заточки нужно золото")
        return
    remove_item(bag, "золото")
    item["damage"] += 1
    print(item["name"], "теперь с уроном", item["damage"])


def main():
    seed = input("Сид (Enter — случайный): ").strip()
    if seed == "":
        seed = str(random.randint(1000, 9999))
    random.seed(seed)
    print("Сид:", seed)
    field = make_field(LEVEL)
    player = Player(random_floor(field, None))
    seen = []
    monster = random_floor(field, player.pos)
    monster_hp = 3
    while True:
        print()
        remember(field, player.pos, seen)
        draw(field, player.pos, monster, seen)
        print("Здоровье:", player.hp, "Урон:", power(player.bag), "Предметов:", len(player.bag))
        key = input("w a s d — ходить, i сумка, x выбросить, o сортировка, r наоборот, f найти, u заточить, q выход: ").lower()
        key = RU.get(key, key)
        if key == "q":
            print("Пока!")
            break
        if key == "i":
            show_bag(player.bag)
            continue
        if key == "x":
            drop_item(player.bag)
            continue
        if key == "o":
            player.bag.sort(key=by_name)
            show_bag(player.bag)
            continue
        if key == "r":
            player.bag.reverse()
            show_bag(player.bag[:])
            continue
        if key == "f":
            find_item(player.bag)
            continue
        if key == "u":
            upgrade_item(player.bag)
            continue
        if key not in MOVES:
            print("Нет такой кнопки")
            continue
        new_pos = move(field, player.pos, key, player.bag)
        if new_pos == monster:
            monster_hp = monster_hp - power(player.bag)
            print("Бьёшь монстра! У него осталось:", max(monster_hp, 0))
            if monster_hp <= 0:
                print("Монстр побеждён!")
                monster = None
        else:
            player.pos = new_pos
        x, y = player.pos
        if field[y][x] == "$":
            open_chest(field, player.pos, player.bag)
        if field[y][x] == "K":
            open_key_chest(field, player.pos, player.bag)
        if field[y][x] == "^":
            player.hp = player.hp - 1
            field[y][x] = "!"
            print("Ловушка! Здоровье:", player.hp)
            if player.hp <= 0:
                print()
                draw(field, player.pos, monster, seen, fog=False)
                print("Здоровье кончилось. Игра окончена.")
                break
        if field[y][x] == "P":
            player.pos = teleport(field, player.pos)
        if field[y][x] == "E":
            print()
            draw(field, player.pos, monster, seen, fog=False)
            print("Выход! Ты выбрался. Предметов:", len(player.bag))
            break
        if monster is not None:
            new_monster = move_monster(field, monster, player.pos)
            if new_monster == player.pos:
                player.hp = player.hp - 1
                print("Монстр укусил! Здоровье:", player.hp)
                if player.hp <= 0:
                    print()
                    draw(field, player.pos, monster, seen, fog=False)
                    print("Здоровье кончилось. Игра окончена.")
                    break
            else:
                monster = new_monster


if __name__ == "__main__":
    main()
