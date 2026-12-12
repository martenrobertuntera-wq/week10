import random

fileHeroes = "heroes.txt"
fileVillains = "villains.txt"
fileWeapons = "weapons.txt"

def load_data(filename):
    with open(filename, "r", encoding="utf-8") as file:
        data = []
        for line in file:
            if line.strip() != "":
                data.append(line.strip())
    return data

def attack(attacker, weapon, defender, health):
    damage = len(weapon)
    health = max(health - damage, 0)
    print(f"{attacker} attacks {defender} with {weapon} for {damage} damage!")
    print(f"{defender} has {health} health left.\n")
    return health

randomHero = random.choice(load_data(fileHeroes))
randomVillain = random.choice(load_data(fileVillains))

heroWeapon, villainWeapon = random.sample(load_data(fileWeapons), 2)

heroHealth = 100
villainHealth = 100

print("-----EPIC FIGHT-----")
print(f"Hero: {randomHero} (weapon: {heroWeapon})")
print(f"Villain: {randomVillain} (weapon: {villainWeapon})\n")

roundNumber = 1

while heroHealth > 0 and villainHealth > 0:
    print(f"--- Round {roundNumber} ---")
    villainHealth = attack(randomHero, heroWeapon, randomVillain, villainHealth)

    # the villain can only hit back if still alive
    if villainHealth > 0:
        heroHealth = attack(randomVillain, villainWeapon, randomHero, heroHealth)

    roundNumber += 1

if heroHealth > 0:
    print(f"{randomHero} wins the battle!")
else:
    print(f"{randomVillain} wins the battle!")