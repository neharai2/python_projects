import random

subjects =[
    "Salman Khan",
    "PM Modi Ji",
    "Virat Kohli",
    "Rohit Sharma",
    "Sachin Tendulkar"
]

actions =[
    "playes cricket",
    "is eatng",
    "is riding a horse",
    "is sleeping at",
    "is celebrating the win",
    "is riding a lion"
]

places_or_things =[
      "in the park",
        "in the mall",
        "in the zoo",
        "in the stadium",
        "in the theatre",
        "in the forest",
        "in the river",
        "in the beach",
        "in the city",
        "in the country",
        "in the office",
        "in the home",
        "in the school",
        "in the university",
        "in the hospital",
        "in the gym",
        "in the library",
        "in the museum",
        "in the restaurant",
        "in the cafe",
        "in the hotel",
        "in the apartment",
        "in the classroom",
        "in the lab",
        "in the laboratory",
        "in the laboratory",
        "in the laboratory",

]

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    places_or_thing = random.choice(places_or_things)

    headline = f"BREAKING NEWS : {subject} {action} {places_or_thing}"
    print("\n" + headline)

    user_input = input("\nDo you want to generate another headline? (yes/no)").strip().lower
    if user_input == 'no':
        break

    print("Thank you for using the news generator. Have a great day!")


