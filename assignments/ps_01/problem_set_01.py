# START PROBLEM SET 1
print("Problem Set 1 \n")

# PROBLEM 01
print("\nPROBLEM 01")

# 1frita_batidos = "Frita Batidos"
# zingerman's Delicatessen = "Zingerman's Delicatessen"
# nypd = New York Pizza Depot
hopcat = "HoPcAT"
fleetwood_diner = "Fleetwood Diner"
# tomukun_noodle_bar = "Tomukun Noodle Bar
jerk_pit = "JaMAIcaN JERk PIt"
# mama satto = "Mama Satto"
hola_seoul = "Hola Seoul"
# @shalimar = "Shalimar"

cottage_inn = "Cottage Inn Pizza"
print(cottage_inn)

madras_masala = "Madras Masala"
print(madras_masala)

# PROBLEM 02
print("\nPROBLEM 02")

hopcat_all_lower = str.lower(hopcat)
print(f"all_lower: {hopcat_all_lower}")

jerk_pit_all_upper = str.upper(jerk_pit)
print(f"all_upper: {jerk_pit_all_upper}")

madras_masala_count_m = str.count(str.lower(madras_masala), "m")
print(f"number of letter m: {madras_masala_count_m}")

has_diner = str.endswith(fleetwood_diner, "Diner")
print(has_diner)

starts_seoul = str.startswith(hola_seoul, "Seoul")
print(starts_seoul)

comment = "Great Jamaican food&drinks"
updated_comment = str.replace(comment, "&", " and ")
print(f"updated comment: {updated_comment}")

# PROBLEM 03
print("\nPROBLEM 03")

num_chars = len(updated_comment)
print(f"number of characters: {num_chars}")

restaurants = [
    "Frita Batidos",
    "Zingerman's Delicatessen",
    "New York Pizza Depot",
    "Hopcat",
    "Fleetwood Diner",
    "Tomukun Noodle Bar",
    "Jamaican Jerk Pit",
    "Mama Satto",
    "Hola Seoul",
    "Shalimar",
    "Cottage Inn Pizza",
    "Madras Masala",
]

print(type(restaurants))

num_restaurants = len(restaurants)
print(f"number of restaurants: {num_restaurants}")

# PROBLEM 04
print("\nPROBLEM 04")
plain_cheese_pizza = 18.99
garlic_knots = 6.99
soda = 7.00
oreo_cookie_shake = 10.49
white_pizza = 22.25
mozzarella_sticks = 17.99

total_price = (
    4 * plain_cheese_pizza
    + 5 * garlic_knots
    + 2 * soda
    + 5 * oreo_cookie_shake
    + 1 * white_pizza
    + 2 * mozzarella_sticks
)
print(f"total price: {total_price}")

total_bill = total_price * 1.21  # including 15% tip and 6% tax
print(f"total bill: {total_bill:.2f}")

each_pay = total_bill / 6

print(f"each person pays: {each_pay}")

# PROBLEM 05
print("\nPROBLEM 05")

print(f"Someone said '{updated_comment}' on Yelp for the restaurant {jerk_pit_all_upper}.")

# PROBLEM 06
print("\nPROBLEM 06")

jerk_pot = 120
coconut_shrimp = 95
jerk_wings = 80
caesar_salad = 45
jerk_tofu = 60
oxtail = 30

total_orders = jerk_pot + coconut_shrimp + jerk_wings + caesar_salad + jerk_tofu + oxtail


def calc_pct(dish_count, total):
    return round((dish_count / total) * 100, 2)


jerk_pot_pct = calc_pct(jerk_pot, total_orders)
coconut_shrimp_pct = calc_pct(coconut_shrimp, total_orders)
jerk_wings_pct = calc_pct(jerk_wings, total_orders)
caesar_salad_pct = calc_pct(caesar_salad, total_orders)
jerk_tofu_pct = calc_pct(jerk_tofu, total_orders)
oxtail_pct = calc_pct(oxtail, total_orders)

# TODO Call print()
print(
    f"Jerk Pot: {jerk_pot_pct}%",
    f"\nCoconut Shrimp: {coconut_shrimp_pct}%",
    f"\nJerk Wings: {jerk_wings_pct}%",
    f"\nCaesar Salad: {caesar_salad_pct}%",
    f"\nJerk Tofu: {jerk_tofu_pct}%",
    f"\nOxtail: {oxtail_pct}%",
)

# PROBLEM 07
print("\nPROBLEM 07")

review = """First time trying Jamaican Jerk Pit, and it was a lovely experience. There is seating on
the ground floor when you walk in with additional seating downstairs. The waitress welcomed us and
provided thorough and very helpful recommendations to make our first visit well worth it. Ordered
the curry goat and Jamaican chicken and both were packed with flavor with the meat easily
falling off the bones. Mixing in the sauce with the rice was a great idea too. Festivals were
strangely addicting. Very simple in appearance and taste but I couldn't stop eating them. Crispy
on the outside, soft in the inside. I have had fried plantains with sugar before and it was as
expected. I would recommend!
"""

total_chars = len(review)
print(f"\n7.1 total characters: {total_chars}")

dots = str.count(review, ".")
exclamations = str.count(review, "!")
sentence_count = dots + exclamations
print(f"\n7.2 sentence count: {sentence_count}")


# END PROBLEM SET
