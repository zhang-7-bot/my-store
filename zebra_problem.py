"""使用 Python 求解经典“斑马问题”（Einstein's Riddle）。

题目设定（经典版本）：
- 有五栋不同颜色的房子，每栋房子里住着不同国籍的人。
- 每个人喝不同的饮料、抽不同的香烟、养不同的宠物。
- 根据一组线索，推断：谁养斑马？谁喝水？
"""

from itertools import permutations


def imright(h1: int, h2: int) -> bool:
    """h1 在 h2 的右边（紧邻）。"""
    return h1 - h2 == 1


def nextto(h1: int, h2: int) -> bool:
    """h1 与 h2 相邻。"""
    return abs(h1 - h2) == 1


def solve_zebra_problem() -> dict:
    """返回斑马问题的完整解。"""
    houses = [1, 2, 3, 4, 5]  # 从左到右
    first, middle = 1, 3

    orderings = list(permutations(houses))

    for red, green, ivory, yellow, blue in orderings:
        if not imright(green, ivory):
            continue

        for Englishman, Spaniard, Ukrainian, Norwegian, Japanese in orderings:
            if Englishman != red:
                continue
            if Norwegian != first:
                continue
            if not nextto(Norwegian, blue):
                continue

            for coffee, tea, milk, orange_juice, water in orderings:
                if coffee != green:
                    continue
                if Ukrainian != tea:
                    continue
                if milk != middle:
                    continue

                for OldGold, Kools, Chesterfields, LuckyStrike, Parliaments in orderings:
                    if Kools != yellow:
                        continue
                    if LuckyStrike != orange_juice:
                        continue
                    if Japanese != Parliaments:
                        continue

                    for dog, snails, fox, horse, zebra in orderings:
                        if Spaniard != dog:
                            continue
                        if OldGold != snails:
                            continue
                        if not nextto(Chesterfields, fox):
                            continue
                        if not nextto(Kools, horse):
                            continue

                        # 找到唯一解
                        residents = {
                            "Englishman": Englishman,
                            "Spaniard": Spaniard,
                            "Ukrainian": Ukrainian,
                            "Norwegian": Norwegian,
                            "Japanese": Japanese,
                        }

                        who_drinks_water = next(name for name, pos in residents.items() if pos == water)
                        who_owns_zebra = next(name for name, pos in residents.items() if pos == zebra)

                        # 构造每栋房子的完整画像
                        colors = {red: "red", green: "green", ivory: "ivory", yellow: "yellow", blue: "blue"}
                        nations = {v: k for k, v in residents.items()}
                        drinks = {
                            coffee: "coffee",
                            tea: "tea",
                            milk: "milk",
                            orange_juice: "orange_juice",
                            water: "water",
                        }
                        smokes = {
                            OldGold: "OldGold",
                            Kools: "Kools",
                            Chesterfields: "Chesterfields",
                            LuckyStrike: "LuckyStrike",
                            Parliaments: "Parliaments",
                        }
                        pets = {dog: "dog", snails: "snails", fox: "fox", horse: "horse", zebra: "zebra"}

                        house_details = []
                        for i in houses:
                            house_details.append(
                                {
                                    "house": i,
                                    "color": colors[i],
                                    "nationality": nations[i],
                                    "drink": drinks[i],
                                    "smoke": smokes[i],
                                    "pet": pets[i],
                                }
                            )

                        return {
                            "who_drinks_water": who_drinks_water,
                            "who_owns_zebra": who_owns_zebra,
                            "houses": house_details,
                        }

    raise RuntimeError("未找到可行解，请检查题目线索是否正确。")


if __name__ == "__main__":
    result = solve_zebra_problem()
    print("斑马问题求解结果：")
    print(f"- 喝水的人: {result['who_drinks_water']}")
    print(f"- 养斑马的人: {result['who_owns_zebra']}")
    print("\n每栋房子的详细信息（从左到右）：")
    for h in result["houses"]:
        print(
            f"  房子{h['house']}: color={h['color']}, nationality={h['nationality']}, "
            f"drink={h['drink']}, smoke={h['smoke']}, pet={h['pet']}"
        )
