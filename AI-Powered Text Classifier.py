from textblob import TextBlob
import os

# Simple training dataset 
training_data = [
    ("I love this internship.", "positive"),
    ("I love this !", "positive"),
    ("This is great!", "positive"),
    ("I'm so happy!", "positive"),
    ("This is exactly what I needed!", "positive"),
    ("I hate this!", "negative"),
    ("This is terrible!", "negative"),
    ("I'm so sad!", "negative"),
    ("You've failed to meet expectations!", "negative"),
    ("This is a book.", "neutral"),
    ("It's a table.", "neutral"),
    ("The document contains 15 pages.", "neutral"),
    ("The room temperature is 22 degrees.", "neutral"),
    ("Neither good nor bad.", "neutral"),
    ("I have mixed feelings about this.", "neutral")

]

# Initialize counters for optional bonus
sentiment_counts = {
    "positive": 0,
    "negative": 0,
    "neutral": 0
}

# Output file for saving results
OUTPUT_FILE = "sentiment_results.txt"

def classify_sentiment(text):
    """
    Classify the sentiment of the given text using TextBlob.
    Returns 'positive', 'negative', or 'neutral' based on the polarity score.
    """
    analysis = TextBlob(text)
    
    # TextBlob provides polarity 
    if analysis.sentiment.polarity > 0.05:
        return "positive"
    elif analysis.sentiment.polarity < -0.05:
        return "negative"
    else:
        return "neutral"

def save_to_file(text, sentiment):
    """Append the text and its sentiment classification to the output file."""
    with open(OUTPUT_FILE, 'a') as f:
        f.write(f"Text: {text}\nSentiment: {sentiment}\n\n")

def main():
    print("Simple Sentiment Classifier")
    print("Type 'quit' to exit\n")
    
    # Create or clear the output file at the start
    if os.path.exists(OUTPUT_FILE):
        open(OUTPUT_FILE, 'w').close()
    
    while True:
        user_input = input("Enter your text: ")
        
        if user_input.lower() == 'quit':
            break
        
        if not user_input.strip():
            print("Please enter some text.")
            continue
        
        sentiment = classify_sentiment(user_input)
        sentiment_counts[sentiment] += 1
        
        print(f"Sentiment: {sentiment.capitalize()}\n")
        
        # Save to file (optional bonus)
        save_to_file(user_input, sentiment)
    
    # Print summary (optional bonus)
    print("\nSession Summary:")
    print(f"Positive inputs: {sentiment_counts['positive']}")
    print(f"Negative inputs: {sentiment_counts['negative']}")
    print(f"Neutral inputs: {sentiment_counts['neutral']}")
    print(f"\nResults saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()