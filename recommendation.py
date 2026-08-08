# Project 3: AI Recommendation Logic
# AI-Based Movie Recommendation System

movies = {
    "Inception": ["science fiction", "thriller", "action"],
    "Interstellar": ["science fiction", "adventure", "drama"],
    "Avengers": ["action", "adventure", "superhero"],
    "The Hangover": ["comedy"],
    "3 Idiots": ["comedy", "drama"],
    "Titanic": ["romance", "drama"],
    "John Wick": ["action", "thriller"],
    "The Conjuring": ["horror", "thriller"]
}

print("====================================")
print("   AI MOVIE RECOMMENDATION SYSTEM")
print("====================================")

print("\nAvailable interests:")
print("action")
print("comedy")
print("science fiction")
print("adventure")
print("drama")
print("romance")
print("horror")
print("thriller")
print("superhero")

# Take user input
user_input = input("\nEnter your interests separated by comma: ")

# Convert input into lowercase list
preferences = [
    item.strip().lower()
    for item in user_input.split(",")
]

# Calculate matching score
recommendations = []

for movie, genres in movies.items():

    score = 0

    for preference in preferences:
        if preference in genres:
            score += 1

    if score > 0:
        recommendations.append((movie, score))

# Sort recommendations by highest score
recommendations.sort(key=lambda x: x[1], reverse=True)

# Display recommendations
print("\n========== RECOMMENDATIONS ==========")

if recommendations:
    for movie, score in recommendations:
        print(f"{movie}  →  Match Score: {score}")

else:
    print("Sorry! No matching movies found.")

print("\nThank you for using the system!")