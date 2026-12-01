def partOne(things):
    occurances = {}
    for i in things:
        if i in occurances:
            occurances[i] += 1
        else:
            occurances[i] = 1
    top3 = sorted(occurances.items(), key=lambda item: item[1])[-3:]
    return top3[0][0] * top3[1][0] * top3[2][0]


def partTwo(things):
    occurances = {}
    for i in things:
        if i in occurances:
            occurances[i] += 1
        else:
            occurances[i] = 1
    top3 = sorted(occurances.items(), key=lambda item: item[1])[:3]
    return top3[0][0] * top3[1][0] * top3[2][0]


def main():
    with open("01.txt") as f:
        content = list(map(lambda numStr: int(numStr), f.readlines()))
    print(partOne(content))
    print(partTwo(content))


if __name__ == "__main__":
    main()
