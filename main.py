# Title: 12-Minute Toasted-Miso Pork Ramen for One
#
# Three candidates, self-scored before choosing:
# 1. "Fry 80g pork in 1 tsp sesame oil, toast 1 tbsp miso 30s, add 350ml
#    water, 1 tsp dashi, 1 tsp soy, simmer 6 min; boil 90g ramen 2 min,
#    drain in, top 6-min egg, scallion, chili oil; swirl, slurp."
#    Broth is built in order, every quantity/timing is exact, and toasting
#    the miso in pork fat is a real, memorable trick. Strongest: chosen.
# 2. "Simmer 350ml water with 1 tsp dashi, 1 tbsp miso, 1 tsp soy, 80g
#    pork, 8 min; boil 90g ramen 2 min, drain into broth, top with 6-min
#    egg, scallion, chili oil; swirl bowl to emulsify fat, slurp hot."
#    Cookable and precise, but everything goes in at once, so the broth
#    reads assembled rather than built; the swirl trick is weaker.
# 3. "Whisk 1 tbsp tahini, 1 tsp soy, 1 tsp vinegar in bowl; pour over
#    300ml hot dashi, add 90g ramen boiled 90s, 60g minced pork fried
#    3 min, egg, scallion; stir bottom-up and eat."
#    Shortest and the bowl-sauce method is neat, but the egg has no timing
#    and the broth is thinner on seasoning detail than candidate 1.

LINE = (
    "Fry 80g pork belly slices in 1 tsp oil, toast 1 tbsp miso 30s, add "
    "350ml water, 1 tsp dashi, 1 tsp soy, simmer 6 min; boil 90g ramen "
    "2 min, drain in, top 6-min egg, scallion, chili oil; swirl, slurp."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        print(LINE)


if __name__ == "__main__":
    main()
