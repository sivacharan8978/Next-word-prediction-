
sentences = [
    "I love machine learning",
    "I love artificial intelligence",
    "Machine learning is useful",
    "I love Python",
    "Artificial intelligence is future"
]

word = input("Enter a word: ").lower()

predictions = []

for sentence in sentences:
    words = sentence.lower().split()

    for i in range(len(words)-1):
        if words[i] == word:
            predictions.append(words[i+1])

if predictions:
    print("Next word:",
          max(set(predictions), key=predictions.count))
else:
    print("Word not found")
  
