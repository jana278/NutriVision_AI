# nutrition_data.py
# Nutritional metadata database mapped to Food-101 classes (per standard serving)

FOOD_NUTRITION_DB = {
    "apple_pie": {"calories": 296, "protein": 2.4, "carbs": 42.0, "fats": 13.5, "category": "Dessert", "tip": "High in added sugars; pair with Greek yogurt to slow glucose spikes."},
    "baby_back_ribs": {"calories": 360, "protein": 26.0, "carbs": 14.0, "fats": 22.0, "category": "Meat & Grill", "tip": "Rich in protein, but watch BBQ sauce sugars and saturated fat."},
    "baklava": {"calories": 334, "protein": 5.0, "carbs": 38.0, "fats": 18.0, "category": "Dessert", "tip": "Calorie-dense sweet; stick to one small piece and drink water."},
    "beef_carpaccio": {"calories": 190, "protein": 24.0, "carbs": 1.5, "fats": 9.5, "category": "Appetizer", "tip": "Lean high-protein starter; pair with leafy greens for fiber."},
    "beef_tartare": {"calories": 240, "protein": 22.0, "carbs": 2.0, "fats": 15.0, "category": "Appetizer", "tip": "High protein and iron; balance with whole-grain toast or veggies."},
    "beet_salad": {"calories": 165, "protein": 4.5, "carbs": 18.0, "fats": 8.5, "category": "Salad", "tip": "Great source of nitrates and antioxidants for blood flow."},
    "beignets": {"calories": 340, "protein": 5.5, "carbs": 44.0, "fats": 15.5, "category": "Dessert", "tip": "Deep-fried pastry; balance your next meal with lean protein and fiber."},
    "bibimbap": {"calories": 490, "protein": 24.0, "carbs": 68.0, "fats": 13.0, "category": "Balanced Bowl", "tip": "Well-rounded meal with veggies, protein, and complex carbs."},
    "bread_pudding": {"calories": 310, "protein": 7.5, "carbs": 46.0, "fats": 10.5, "category": "Dessert", "tip": "High carb load; keep dinner light on starches."},
    "breakfast_burrito": {"calories": 450, "protein": 22.0, "carbs": 42.0, "fats": 21.0, "category": "Breakfast", "tip": "Filling breakfast; add salsa instead of extra cheese to save calories."},
    "bruschetta": {"calories": 180, "protein": 5.0, "carbs": 26.0, "fats": 6.5, "category": "Appetizer", "tip": "Light starter rich in lycopene from fresh tomatoes."},
    "caesar_salad": {"calories": 310, "protein": 10.0, "carbs": 12.0, "fats": 25.0, "category": "Salad", "tip": "Dressing adds hidden fats; add grilled chicken for a complete meal."},
    "cannoli": {"calories": 280, "protein": 6.0, "carbs": 31.0, "fats": 14.5, "category": "Dessert", "tip": "Enjoy mindfully; follow up with herbal tea or water."},
    "caprese_salad": {"calories": 250, "protein": 14.0, "carbs": 6.0, "fats": 19.0, "category": "Salad", "tip": "Fresh and low-carb with healthy fats from olive oil and mozzarella."},
    "carrot_cake": {"calories": 380, "protein": 4.5, "carbs": 48.0, "fats": 19.0, "category": "Dessert", "tip": "Cream cheese frosting adds extra fat; share a slice."},
    "ceviche": {"calories": 175, "protein": 25.0, "carbs": 11.0, "fats": 3.0, "category": "Seafood", "tip": "Ultra-lean, high-protein seafood dish rich in vitamin C."},
    "cheesecake": {"calories": 410, "protein": 7.0, "carbs": 34.0, "fats": 27.0, "category": "Dessert", "tip": "High in saturated fats; opt for a lighter dinner tonight."},
    "cheese_plate": {"calories": 390, "protein": 21.0, "carbs": 8.0, "fats": 31.0, "category": "Snack", "tip": "High protein and calcium, but calorie-dense—watch portion size."},
    "chicken_curry": {"calories": 430, "protein": 29.0, "carbs": 24.0, "fats": 23.0, "category": "Main Course", "tip": "Great protein and anti-inflammatory spices; watch creamy sauces."},
    "chicken_quesadilla": {"calories": 480, "protein": 27.0, "carbs": 38.0, "fats": 24.0, "category": "Main Course", "tip": "Solid protein; add a side salad for extra micronutrients."},
    "chicken_wings": {"calories": 430, "protein": 30.0, "carbs": 8.0, "fats": 31.0, "category": "Fast Food", "tip": "High protein, high fat; pair with celery sticks and water."},
    "chocolate_cake": {"calories": 420, "protein": 5.5, "carbs": 56.0, "fats": 20.0, "category": "Dessert", "tip": "High sugar spike; take a 15-minute walk after eating."},
    "chocolate_mousse": {"calories": 320, "protein": 5.0, "carbs": 32.0, "fats": 19.0, "category": "Dessert", "tip": "Rich dessert; keep remaining daily fats low."},
    "churros": {"calories": 350, "protein": 4.0, "carbs": 43.0, "fats": 18.0, "category": "Dessert", "tip": "Fried dough with sugar; prioritize lean protein in your next meal."},
    "clam_chowder": {"calories": 290, "protein": 12.0, "carbs": 24.0, "fats": 16.0, "category": "Soup", "tip": "Cream-based soup; pair with a light green salad."},
    "club_sandwich": {"calories": 520, "protein": 31.0, "carbs": 44.0, "fats": 24.0, "category": "Sandwich", "tip": "High protein sandwich; skip mayo or fries to keep calories balanced."},
    "crab_cakes": {"calories": 280, "protein": 21.0, "carbs": 16.0, "fats": 14.5, "category": "Seafood", "tip": "Good lean seafood protein; squeeze fresh lemon instead of tartar sauce."},
    "creme_brulee": {"calories": 340, "protein": 5.0, "carbs": 31.0, "fats": 22.0, "category": "Dessert", "tip": "High in cream and sugar; enjoy as an occasional treat."},
    "croque_madame": {"calories": 540, "protein": 29.0, "carbs": 36.0, "fats": 31.0, "category": "Breakfast", "tip": "Very filling; balance the day with light vegetables and lean meat."},
    "cup_cakes": {"calories": 305, "protein": 3.0, "carbs": 45.0, "fats": 13.0, "category": "Dessert", "tip": "Quick carbs; pair with unsweetened coffee or green tea."},
    "deviled_eggs": {"calories": 190, "protein": 11.0, "carbs": 2.0, "fats": 15.0, "category": "Appetizer", "tip": "Keto-friendly, nutrient-dense protein snack."},
    "donuts": {"calories": 310, "protein": 4.0, "carbs": 38.0, "fats": 16.0, "category": "Dessert", "tip": "Refined carbs and fats; add a protein shake if eating for breakfast."},
    "dumplings": {"calories": 270, "protein": 13.0, "carbs": 34.0, "fats": 8.5, "category": "Main Course", "tip": "Steamed dumplings are much lower in fat than pan-fried ones."},
    "edamame": {"calories": 150, "protein": 13.0, "carbs": 12.0, "fats": 5.5, "category": "Healthy Snack", "tip": "Excellent plant-based complete protein and dietary fiber!"},
    "eggs_benedict": {"calories": 510, "protein": 24.0, "carbs": 28.0, "fats": 33.0, "category": "Breakfast", "tip": "Hollandaise sauce is calorie-rich; great post-workout protein."},
    "escargots": {"calories": 210, "protein": 18.0, "carbs": 4.0, "fats": 13.5, "category": "Appetizer", "tip": "High protein and low carb, cooked in garlic herb butter."},
    "falafel": {"calories": 330, "protein": 13.0, "carbs": 32.0, "fats": 17.0, "category": "Main Course", "tip": "Good plant protein and fiber; pair with tahini salad instead of extra bread."},
    "filet_mignon": {"calories": 380, "protein": 36.0, "carbs": 0.0, "fats": 25.0, "category": "Meat & Grill", "tip": "Top-tier lean beef protein and iron; pair with steamed broccoli."},
    "fish_and_chips": {"calories": 640, "protein": 28.0, "carbs": 58.0, "fats": 32.0, "category": "Fast Food", "tip": "High calorie fried meal; keep your next meal very light."},
    "foie_gras": {"calories": 410, "protein": 11.0, "carbs": 4.0, "fats": 39.0, "category": "Appetizer", "tip": "Extremely fat-dense; keep portion small."},
    "french_fries": {"calories": 365, "protein": 4.0, "carbs": 48.0, "fats": 17.0, "category": "Side Dish", "tip": "High glycemic carbs and oil; pair with grilled protein to balance blood sugar."},
    "french_onion_soup": {"calories": 260, "protein": 11.0, "carbs": 24.0, "fats": 13.0, "category": "Soup", "tip": "Warming starter; watch sodium levels and drink extra water."},
    "french_toast": {"calories": 390, "protein": 12.0, "carbs": 48.0, "fats": 16.0, "category": "Breakfast", "tip": "Use berries instead of heavy syrup to cut excess sugar."},
    "fried_calamari": {"calories": 340, "protein": 18.0, "carbs": 24.0, "fats": 19.0, "category": "Seafood", "tip": "Good protein, though breaded and fried; squeeze lemon to aid digestion."},
    "fried_rice": {"calories": 420, "protein": 14.0, "carbs": 58.0, "fats": 14.0, "category": "Main Course", "tip": "Carb-rich dish; add extra egg whites or shrimp for higher protein."},
    "frozen_yogurt": {"calories": 195, "protein": 5.0, "carbs": 36.0, "fats": 3.5, "category": "Dessert", "tip": "Lower fat alternative to ice cream; top with fresh fruit."},
    "garlic_bread": {"calories": 270, "protein": 6.0, "carbs": 33.0, "fats": 12.5, "category": "Side Dish", "tip": "Refined carbs and butter; limit to 1–2 slices alongside pasta."},
    "gnocchi": {"calories": 370, "protein": 9.5, "carbs": 62.0, "fats": 9.0, "category": "Main Course", "tip": "Potato-based pasta high in carbs; great before an intense workout."},
    "greek_salad": {"calories": 210, "protein": 7.0, "carbs": 11.0, "fats": 16.0, "category": "Healthy Salad", "tip": "Heart-healthy olive oil, feta, and crisp veggies—great micronutrient boost!"},
    "grilled_cheese_sandwich": {"calories": 400, "protein": 16.0, "carbs": 34.0, "fats": 22.0, "category": "Sandwich", "tip": "Pair with tomato soup for added vitamins and satiety."},
    "grilled_salmon": {"calories": 370, "protein": 34.0, "carbs": 0.0, "fats": 24.0, "category": "Healthy Grill", "tip": "Superfood! Loaded with Omega-3 fatty acids and high-quality protein."},
    "guacamole": {"calories": 230, "protein": 3.0, "carbs": 12.0, "fats": 21.0, "category": "Healthy Dip", "tip": "Rich in monounsaturated healthy fats, potassium, and fiber."},
    "gyoza": {"calories": 250, "protein": 11.0, "carbs": 30.0, "fats": 9.0, "category": "Appetizer", "tip": "Balanced bite-sized protein and carbs; pair with steamed edamame."},
    "hamburger": {"calories": 540, "protein": 29.0, "carbs": 41.0, "fats": 28.0, "category": "Fast Food", "tip": "Solid protein source; skip sugary sodas and opt for water."},
    "hot_and_sour_soup": {"calories": 140, "protein": 9.0, "carbs": 14.0, "fats": 5.0, "category": "Soup", "tip": "Low-calorie, high-volume starter that helps control appetite."},
    "hot_dog": {"calories": 320, "protein": 12.0, "carbs": 25.0, "fats": 19.0, "category": "Fast Food", "tip": "Processed meat; balance your day with fresh vegetables and lean protein."},
    "huevos_rancheros": {"calories": 410, "protein": 20.0, "carbs": 36.0, "fats": 21.0, "category": "Breakfast", "tip": "Great mix of eggs, beans, and fiber to keep you full for hours."},
    "hummus": {"calories": 210, "protein": 7.5, "carbs": 20.0, "fats": 12.0, "category": "Healthy Dip", "tip": "Rich in plant protein, fiber, and heart-healthy olive oil."},
    "ice_cream": {"calories": 280, "protein": 4.5, "carbs": 33.0, "fats": 15.0, "category": "Dessert", "tip": "High sugar and fat; stick to a single scoop."},
    "lasagna": {"calories": 490, "protein": 26.0, "carbs": 42.0, "fats": 24.0, "category": "Main Course", "tip": "Hearty balanced macros; pair with a side green salad."},
    "lobster_bisque": {"calories": 310, "protein": 13.0, "carbs": 16.0, "fats": 21.0, "category": "Soup", "tip": "Rich cream soup; follow with a light protein-focused meal."},
    "lobster_roll_sandwich": {"calories": 460, "protein": 24.0, "carbs": 38.0, "fats": 23.0, "category": "Seafood", "tip": "High lean seafood protein; watch butter/mayo dressing."},
    "macaroni_and_cheese": {"calories": 470, "protein": 17.0, "carbs": 49.0, "fats": 22.0, "category": "Main Course", "tip": "High in carbs and fats; add grilled chicken breast to boost protein."},
    "macarons": {"calories": 220, "protein": 3.5, "carbs": 31.0, "fats": 9.5, "category": "Dessert", "tip": "Light almond-flour treat; easy to fit into daily calorie goals."},
    "miso_soup": {"calories": 85, "protein": 6.0, "carbs": 9.0, "fats": 2.5, "category": "Healthy Soup", "tip": "Ultra-light probiotic soup great for gut health and hydration."},
    "mussels": {"calories": 220, "protein": 24.0, "carbs": 8.0, "fats": 9.0, "category": "Seafood", "tip": "Packed with lean protein, iron, and vitamin B12."},
    "nachos": {"calories": 560, "protein": 16.0, "carbs": 52.0, "fats": 32.0, "category": "Snack", "tip": "High calorie density; share with friends and load up on salsa/jalapenos."},
    "omelette": {"calories": 290, "protein": 21.0, "carbs": 3.0, "fats": 21.0, "category": "Healthy Breakfast", "tip": "High-protein, low-carb powerhouse; add spinach and peppers for fiber."},
    "onion_rings": {"calories": 380, "protein": 4.5, "carbs": 44.0, "fats": 21.0, "category": "Side Dish", "tip": "Deep-fried side; balance with a lean grilled main dish."},
    "oysters": {"calories": 140, "protein": 16.0, "carbs": 8.0, "fats": 4.0, "category": "Seafood", "tip": "Low-calorie superfood rich in zinc and lean protein."},
    "pad_thai": {"calories": 480, "protein": 21.0, "carbs": 62.0, "fats": 16.0, "category": "Main Course", "tip": "Good energy meal; ask for extra tofu/shrimp and light peanuts."},
    "paella": {"calories": 450, "protein": 25.0, "carbs": 54.0, "fats": 14.0, "category": "Main Course", "tip": "Balanced seafood/chicken and rice dish with saffron antioxidants."},
    "pancakes": {"calories": 380, "protein": 9.0, "carbs": 58.0, "fats": 12.0, "category": "Breakfast", "tip": "High carbohydrate breakfast; add eggs or Greek yogurt for protein."},
    "panna_cotta": {"calories": 310, "protein": 4.5, "carbs": 28.0, "fats": 20.0, "category": "Dessert", "tip": "Cream-based dessert; top with fresh berries for antioxidants."},
    "peking_duck": {"calories": 440, "protein": 27.0, "carbs": 18.0, "fats": 29.0, "category": "Main Course", "tip": "High protein; remove excess skin if aiming to cut saturated fats."},
    "pho": {"calories": 380, "protein": 26.0, "carbs": 48.0, "fats": 8.0, "category": "Healthy Soup", "tip": "Hydrating, high-protein, low-fat broth noodle soup—great recovery meal!"},
    "pizza": {"calories": 550, "protein": 22.0, "carbs": 60.0, "fats": 24.0, "category": "Fast Food", "tip": "Calorie-dense; pair 2 slices with a big side salad to stay full."},
    "pork_chop": {"calories": 340, "protein": 32.0, "carbs": 0.0, "fats": 22.0, "category": "Meat & Grill", "tip": "High protein and zero carbs; serve with roasted vegetables."},
    "poutine": {"calories": 580, "protein": 16.0, "carbs": 56.0, "fats": 33.0, "category": "Fast Food", "tip": "Heavy in fats and carbs; keep your next meal light and high-protein."},
    "prime_rib": {"calories": 490, "protein": 35.0, "carbs": 0.0, "fats": 38.0, "category": "Meat & Grill", "tip": "Very rich in protein and iron, but high in saturated fat."},
    "pulled_pork_sandwich": {"calories": 510, "protein": 28.0, "carbs": 49.0, "fats": 22.0, "category": "Sandwich", "tip": "High protein; watch sweet BBQ sauce and pair with coleslaw."},
    "ramen": {"calories": 490, "protein": 23.0, "carbs": 58.0, "fats": 18.0, "category": "Main Course", "tip": "Comforting meal; high in sodium, so drink plenty of water afterward."},
    "ravioli": {"calories": 410, "protein": 18.0, "carbs": 52.0, "fats": 14.0, "category": "Main Course", "tip": "Opt for marinara sauce over heavy cream sauce to keep calories moderate."},
    "red_velvet_cake": {"calories": 410, "protein": 5.0, "carbs": 52.0, "fats": 21.0, "category": "Dessert", "tip": "High sugar and fat; enjoy a small portion and stay active."},
    "risotto": {"calories": 430, "protein": 11.0, "carbs": 58.0, "fats": 16.0, "category": "Main Course", "tip": "Creamy carb dish; add grilled shrimp or mushrooms for extra volume."},
    "samosa": {"calories": 290, "protein": 6.5, "carbs": 34.0, "fats": 14.5, "category": "Snack", "tip": "Fried pastry; pair with mint chutney and a protein-rich main."},
    "sashimi": {"calories": 180, "protein": 30.0, "carbs": 2.0, "fats": 5.0, "category": "Healthy Seafood", "tip": "Pure lean protein and Omega-3s with almost zero carbs!"},
    "scallops": {"calories": 210, "protein": 28.0, "carbs": 6.0, "fats": 8.0, "category": "Seafood", "tip": "Lean, high-protein seafood; pair with asparagus or quinoa."},
    "seaweed_salad": {"calories": 110, "protein": 3.0, "carbs": 16.0, "fats": 4.0, "category": "Healthy Salad", "tip": "Low-calorie, rich in iodine, minerals, and gut-friendly fiber."},
    "shrimp_and_grits": {"calories": 460, "protein": 26.0, "carbs": 44.0, "fats": 20.0, "category": "Main Course", "tip": "Great shrimp protein; watch butter and cheese in the grits."},
    "spaghetti_bolognese": {"calories": 480, "protein": 25.0, "carbs": 56.0, "fats": 17.0, "category": "Main Course", "tip": "Well-balanced meat and pasta dish; great pre- or post-workout fuel."},
    "spaghetti_carbonara": {"calories": 550, "protein": 22.0, "carbs": 54.0, "fats": 27.0, "category": "Main Course", "tip": "Rich in egg and cheese fats; pair with steamed greens."},
    "spring_rolls": {"calories": 220, "protein": 7.0, "carbs": 28.0, "fats": 9.0, "category": "Appetizer", "tip": "Fresh rice-paper rolls are much lighter than deep-fried rolls."},
    "steak": {"calories": 420, "protein": 38.0, "carbs": 0.0, "fats": 29.0, "category": "Meat & Grill", "tip": "Muscle-building protein and creatine source; pair with roasted veggies."},
    "strawberry_shortcake": {"calories": 340, "protein": 4.5, "carbs": 48.0, "fats": 14.5, "category": "Dessert", "tip": "Fresh strawberries add vitamin C; keep dinner light on carbs."},
    "sushi": {"calories": 320, "protein": 16.0, "carbs": 48.0, "fats": 7.0, "category": "Healthy Seafood", "tip": "Low-fat, clean carbs and fish protein; watch soy sauce sodium."},
    "tacos": {"calories": 410, "protein": 22.0, "carbs": 36.0, "fats": 19.0, "category": "Main Course", "tip": "Corn tortillas + grilled meat + salsa make a balanced, flavorful meal."},
    "takoyaki": {"calories": 290, "protein": 12.0, "carbs": 35.0, "fats": 11.0, "category": "Snack", "tip": "Savory octopus balls; moderate calories, watch mayo topping."},
    "tiramisu": {"calories": 380, "protein": 6.5, "carbs": 38.0, "fats": 22.0, "category": "Dessert", "tip": "Contains caffeine and mascarpone; enjoy earlier in the day."},
    "tuna_tartare": {"calories": 210, "protein": 27.0, "carbs": 5.0, "fats": 9.0, "category": "Healthy Seafood", "tip": "High lean protein and healthy fats from avocado and sesame."},
    "waffles": {"calories": 390, "protein": 8.5, "carbs": 54.0, "fats": 15.5, "category": "Breakfast", "tip": "Top with Greek yogurt and berries instead of heavy syrup."}
}

DEFAULT_NUTRITION = {
    "calories": 350,
    "protein": 18.0,
    "carbs": 38.0,
    "fats": 14.0,
    "category": "General Meal",
    "tip": "Maintain balanced portions with lean protein, fiber-rich vegetables, and plenty of water."
}


def get_food_info(label: str) -> dict:
    clean_key = label.lower().strip().replace(" ", "_")
    info = FOOD_NUTRITION_DB.get(clean_key, DEFAULT_NUTRITION).copy()
    info["display_name"] = clean_key.replace("_", " ").title()
    return info


def calculate_daily_targets(weight_kg: float, height_cm: float, age: int, gender: str, activity_level: str, goal: str) -> dict:
    """Calculates BMR (Mifflin-St Jeor), TDEE, and daily macro targets."""
    if gender == "Female":
        bmr = (10 * weight_kg) + (6.25 * height_cm) - (5 * age) - 161
    else:
        bmr = (10 * weight_kg) + (6.25 * height_cm) - (5 * age) + 5

    activity_multipliers = {
        "Sedentary (Little/No Exercise)": 1.2,
        "Lightly Active (1–3 days/week)": 1.375,
        "Moderately Active (3–5 days/week)": 1.55,
        "Very Active (6–7 days/week)": 1.725
    }
    tdee = bmr * activity_multipliers.get(activity_level, 1.375)

    if goal == "Weight Loss (-400 kcal)":
        target_calories = max(1200, round(tdee - 400))
    elif goal == "Muscle Gain (+300 kcal)":
        target_calories = round(tdee + 300)
    else:
        target_calories = round(tdee)

    protein_g = round((target_calories * 0.30) / 4)
    carbs_g = round((target_calories * 0.40) / 4)
    fats_g = round((target_calories * 0.30) / 9)

    return {
        "bmr": round(bmr),
        "tdee": round(tdee),
        "calories": target_calories,
        "protein": protein_g,
        "carbs": carbs_g,
        "fats": fats_g
    }