from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import CountVectorizer
import pandas as pd

# Sample Data
data = {
    'Movies': pd.DataFrame({
        'ItemID': [1, 2, 3, 4, 5],
        'Title': ['Inception', 'Avengers', 'Interstellar', 'Iron Man', 'The Dark Knight'],
        'Description': ['dreams sci-fi thriller', 'superheroes team action', 'space sci-fi drama', 'technology suit hero', 'dark hero vigilante']
    }),
    'Books': pd.DataFrame({
        'ItemID': [1, 2, 3, 4, 5],
        'Title': ['1984', 'The Hobbit', 'Harry Potter', 'To Kill a Mockingbird', 'The Great Gatsby'],
        'Description': ['dystopia control surveillance', 'fantasy journey dragon', 'magic school friendship', 'justice race law', 'romance wealth tragedy']
    }),
    'Stores': pd.DataFrame({
        'ItemID': [1, 2, 3, 4, 5],
        'Title': ['BestBuy', 'Walmart', 'Target', 'Costco', 'Amazon'],
        'Description': ['electronics gadgets', 'groceries household', 'clothing food', 'bulk items wholesale', 'online everything']
    })
}

# Recommendation function (Content-Based)
def content_based_recommendation(df, title):
    count = CountVectorizer()
    matrix = count.fit_transform(df['Description'])
    similarity = cosine_similarity(matrix, matrix)

    if title not in df['Title'].values:
        print(f"❌ Item '{title}' not found in the list.")
        return

    idx = df[df['Title'] == title].index[0]
    scores = list(enumerate(similarity[idx]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)[1:4]

    print("\n🔍 Recommended Items:")
    for i, _ in scores:
        print("→", df.iloc[i]['Title'])

# Recommendation function (Collaborative Filtering using dummy similarity matrix)
def collaborative_filtering(df, item_id):
    similarity_matrix = pd.DataFrame(
        [[1, 0.8, 0.7, 0.6, 0.9],
         [0.8, 1, 0.65, 0.7, 0.6],
         [0.7, 0.65, 1, 0.5, 0.75],
         [0.6, 0.7, 0.5, 1, 0.55],
         [0.9, 0.6, 0.75, 0.55, 1]]
    )

    if item_id not in df['ItemID'].values:
        print("❌ Invalid Item ID!")
        return

    index = df[df['ItemID'] == item_id].index[0]
    scores = list(enumerate(similarity_matrix.iloc[index]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)[1:4]

    print("\n🎯 Recommended Items:")
    for i, _ in scores:
        print("→", df.iloc[i]['Title'])

# Main Program
def main():
    print("📚🛍️🎬 Welcome to the Multi-Category Recommendation System!\n")
    print("Choose a category:")
    print("1. Movies")
    print("2. Books")
    print("3. Stores")

    category_choice = input("Enter choice (1-3): ")

    categories = {"1": "Movies", "2": "Books", "3": "Stores"}
    if category_choice not in categories:
        print("❌ Invalid category choice!")
        return

    category = categories[category_choice]
    df = data[category]

    print(f"\nAvailable {category.lower()}:")
    print(df[['ItemID', 'Title']])

    print("\nChoose recommendation method:")
    print("1. Content-Based Filtering (by title)")
    print("2. Collaborative Filtering (by ID)")

    method_choice = input("Enter choice (1 or 2): ")

    if method_choice == "1":
        title = input(f"\nEnter a {category[:-1].lower()} title: ")
        content_based_recommendation(df, title)
    elif method_choice == "2":
        try:
            item_id = int(input(f"\nEnter a {category[:-1].lower()} ID: "))
            collaborative_filtering(df, item_id)
        except ValueError:
            print("❌ Please enter a valid integer ID.")
    else:
        print("❌ Invalid recommendation method!")

# Run the program
if __name__ == "__main__":
    main()
