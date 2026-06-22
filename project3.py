print("=" * 50)
print("🤖 AI Recommendation System")
print("=" * 50)

# Items and their categories
items = {
    "Python Course": ["technology", "programming", "ai"],
    "Football Match": ["sports", "fitness"],
    "AI Chatbot Project": ["technology", "ai", "programming"],
    "Gym Workout Plan": ["fitness", "health"],
    "Netflix Action Movie": ["movies", "entertainment"],
    "Data Science Course": ["technology", "ai", "data"],
    "Cricket Highlights": ["sports"],
    "Music Playlist": ["music", "entertainment"]
}

print("\nAvailable Interests:")
print("technology, programming, ai, sports, fitness")
print("movies, entertainment, music, data, health")

user_input = input(
    "\nEnter your interests (comma separated): "
).lower()

user_preferences = [x.strip() for x in user_input.split(",")]

recommendations = []

for item, categories in items.items():
    score = len(set(user_preferences) & set(categories))

    if score > 0:
        recommendations.append((item, score))

recommendations.sort(key=lambda x: x[1], reverse=True)

print("\n🎯 Recommended Items For You:\n")

if recommendations:
    for item, score in recommendations:
        print(f"✅ {item} (Match Score: {score})")
else:
    print("No recommendations found.")