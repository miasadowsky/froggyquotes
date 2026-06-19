import sqlite3

DB_FILE = "froggyquotes.db"

con = sqlite3.connect(DB_FILE)
cur = con.cursor()

def write_example_data():
    """
    Insert example data into tables created by data.py
    """

    cur.executemany("""
        INSERT OR REPLACE INTO filters
        (filterid, filter)
        VALUES (?, ?)
    """, [
        (1, 'Happy'),
        (2, 'Sad'),
        (3, 'Motivational'),
        (4, 'Silly'),
        (5, 'Random')
    ])

    cur.executemany("""
        INSERT OR REPLACE INTO rarity
        (rareid, rare)
        VALUES (?, ?)
    """, [
        (1, 'Common'),
        (2, 'Rare'),
        (3, 'Legendary')
    ])

    cur.executemany("""
        INSERT OR REPLACE INTO humidity
        (humidid, humid)
        VALUES (?, ?)
    """, [
        (1, 1),  # Dry
        (2, 2),  # Optimal
        (3, 3)   # Humid
    ])

    cur.executemany("""
        INSERT OR REPLACE INTO quotes
        (quoteid, quote, filterid, rareid)
        VALUES (?, ?, ?, ?)
    """, [

        #HAPPY
        (1, "Hop into happiness ٩(◕‿◕)۶", 1, 1),
        (2, "You are doing amazing today o(≧▽≦)o", 1, 1),
        (3, "Smile like a happy frog (◕‿◕)", 1, 1),
        (4, "Good days are ahead, keep jumping! (*￣▽￣)b", 1, 1),
        (5, "Stay bright and bubbly like a little frog (★ω★)", 1, 1),

        #SAD
        (6, "It's okay to feel down sometimes (>_<)", 2, 1),
        (7, "Even rainy days help flowers grow (◕‿◕)♡", 2, 1),
        (8, "Take your time, little frog (｡T ω T｡)", 2, 1),
        (9, "Every low moment will pass (づ◡﹏◡)づ", 2, 1),
        (10, "Rest, recharge, then hop again (>ᴗ•)", 2, 1),

        #MOTIVATIONAL
        (11, "Jump towards your dreams ଘ(੭ˊ꒳​ˋ)੭✧", 3, 1),
        (12, "You are stronger than you think ₍𝄐 ̫𝄐₎", 3, 1),
        (13, "Keep going, one hop at a time (◍ ⌵ ◍)", 3, 1),
        (14, "Ribbit your way to success ૮ ˶ᵔ ᵕ ᵔ˶ ა", 3, 1),
        (15, "Never stop climbing your lily pad (◕‿◕✿)", 3, 1),

        #SILLY
        (16, "Frogs don't care, frogs just vibe (^ω~)", 4, 1),
        (17, "Ribbit happens ₍𝄐⩌𝄐₎", 4, 1),
        (18, "I’m not lazy, I’m energy-saving (=^･ω･^=)", 4, 1),
        (19, "Just one more nap… and another one (￣o￣) zzZZzzZZ", 4, 1),
        (20, "If lost, just blame the frog (¬‿¬ )", 4, 1),
    ])

    cur.executemany("""
        INSERT OR REPLACE INTO frogs
        (frogid, name_de, name_lat, appearance, habitat, lifespan,
        jump_distance, size, weight, breeding_season, distribution,
        is_toxic, rareid, image)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, [

        #LEGENDARY
        (1, 'Morona Santiago Harlequin Frog', 'Atelopus sp.',
        'Bright yellow, black and orange', 'Rainforest streams',
        10, 1.5, 5.0, 20.0, 'Rainy season', 'Ecuador', 1, 3,"Morona_Santiago_Harlequin_Frog.jpg"),

        (2, 'Mittwochsfrosch', 'Lepidobatrachus laevis',
        'Wide flat body', 'Swamps and ponds',
        8, 1.0, 11.0, 400.0, 'Rainy season', 'South America', 0, 3,"Mittwochsfrosch.jpeg"),

        #NORMAL
        (3, 'Fry’s Frog', 'Austrochaperina fryi',
        'Small brown camouflaged', 'Rainforest',
        6, 0.8, 3.0, 5.0, 'Wet season', 'New Guinea', 0, 2,"Frys_Frog.jpg"),

        (4, 'Beautiful Nursery Frog', 'Cophixalus concinnus',
        'Brown patterned', 'Leaf litter',
        5, 0.7, 2.5, 4.0, 'Rainy season', 'Australia', 0, 2,"Beautiful_Nursery_Frog.jpeg"),

        (5, 'Goliath Frog', 'Conraua goliath',
        'Very large green-brown', 'Fast rivers',
        15, 3.0, 32.0, 3000.0, 'Rainy season', 'Africa', 0, 2,"Goliath_Frog.jpeg"),

        (6, 'Cape York Tree Frog', 'Litoria bella',
        'Slender green', 'Trees near water',
        8, 1.5, 5.0, 10.0, 'Rainy season', 'Australia', 0, 2,"Cape_York_Graceful_Tree_Frog.jpg"),

        (7, 'Strawberry Dart Frog', 'Oophaga pumilio',
        'Red blue yellow', 'Rainforest',
        5, 1.0, 2.0, 10.0, 'Year-round', 'Central America', 1, 2,"strawberry_poison_dart_frog.jpg"),

        (8, 'Golden Poison Frog', 'Phyllobates terribilis',
        'Bright yellow', 'Rainforest',
        10, 1.5, 6.0, 30.0, 'Rainy season', 'Colombia', 1, 2,"golden_poison_frog.jpg"),

        (9, 'Desert Rain Frog', 'Breviceps macrops',
        'Round, cute eyes', 'Desert dunes',
        10, 0.2, 5.0, 15.0, 'Year-round', 'Africa', 0, 2,"Desert_rain_frog.jpeg"),

        (10, 'Andean Poison Frog', 'Andinobates opisthomelas',
        'Black and yellow', 'Mountain forest',
        8, 1.0, 2.5, 8.0, 'Rainy season', 'Colombia', 1, 2,"Andinobates_opisthomelas.jpg"),

        (11, 'Lace-Lid Frog', 'Litoria dayi',
        'Green brown', 'Streams',
        10, 1.5, 7.0, 20.0, 'Rainy season', 'Australia', 0, 2,"Australian_Lace-lid.jpg"),

        (12, 'Scaphiophryne Frog', 'Scaphiophryne boribory',
        'Round colorful', 'Dry pools',
        8, 1.0, 6.0, 25.0, 'Rainy season', 'Madagascar', 0, 2,"Scaphiophryne_boribory.jpg"),

        (13, 'Splendid Poison Frog', 'Oophaga speciosa',
        'Very colorful', 'Rainforest',
        6, 1.0, 3.0, 10.0, 'Rainy season', 'Panama', 1, 2,"Splendid_Poison_Frog.jpg"),

        (14, 'Tree-Hole Frog', 'Anodonthyla hutchisoni',
        'Small brown green', 'Tree holes',
        7, 1.0, 3.0, 8.0, 'Rainy season', 'Madagascar', 0, 2,"Hutchinsons_Tree-Hole_Frog.jpg"),

        (15, 'Glass Frog', 'Hyalinobatrachium esmeralda',
        'Transparent underside', 'Leaves',
        8, 1.0, 2.5, 8.0, 'Rainy season', 'South America', 0, 2,"Hyalinobatrachium_esmeralda.jpg"),

        (16, 'Yellow Rainfrog', 'Diasporus citrinobapheus',
        'Yellow', 'Cloud forest',
        6, 0.8, 2.5, 6.0, 'Rainy season', 'Panama', 0, 2,"Yellow_Dyer_Rainfrog.jpeg"),

        (17, 'Reed Frog', 'Heterixalus madagascariensis',
        'Striped yellow green', 'Wetlands',
        8, 1.2, 4.0, 12.0, 'Rainy season', 'Madagascar', 0, 2,"Madagascar_Reed_Frog.jpg"),

        (18, 'Horned Toad', 'Megophrys zhangi',
        'Leaf-like', 'Mountain forest',
        10, 1.0, 8.0, 50.0, 'Rainy season', 'China', 0, 2,"Zhangs_Horned_Toad .jpeg"),

        (19, 'Green Tree Frog', 'Hyla arborea',
        'Bright green', 'Forests',
        15, 2.0, 4.0, 8.0, 'Spring', 'Europe', 0, 1,"European_green_tree_frog.jpg"),

        (20, 'Moor Frog', 'Rana arvalis',
        'Blue breeding color', 'Wetlands',
        10, 1.5, 6.0, 20.0, 'Spring', 'Europe', 0, 1,"moor_frog.jpg"),

        (21, 'Blue Poison Frog', 'Dendrobates azureus',
        'Bright blue', 'Rainforest',
        10, 1.0, 5.0, 15.0, 'Rainy season', 'South America', 1, 2,"blue_poison_dart_frog.jpg"),

        (22, 'Black Micro Frog', 'Melanobatrachus sp.',
        'Dark small', 'Forest floor',
        6, 1.0, 3.0, 6.0, 'Rainy season', 'India', 0, 2,"Melanobatrachus.jpeg"),
])
    
    con.commit()
    print("Sample data inserted successfully")

if __name__ == "__main__":
    write_example_data()
