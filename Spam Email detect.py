import math
import re
from collections import Counter

# Sample data
emails = [
    "Win free money now click here",
    "Congratulations you won a prize",
    "Free offer limited time deal",
    "Meeting tomorrow at 10am",
    "Please review the document",
    "Your invoice is attached"
]

labels = [1, 1, 1, 0, 0, 0]  # 1 = spam, 0 = not spam


def tokenize(text):
    return re.findall(r"\b\w+\b", text.lower())


def train_naive_bayes(emails, labels):
    spam_count = 0
    ham_count = 0
    spam_words = Counter()
    ham_words = Counter()

    for email, label in zip(emails, labels):
        tokens = tokenize(email)
        if label == 1:
            spam_count += 1
            spam_words.update(tokens)
        else:
            ham_count += 1
            ham_words.update(tokens)

    vocabulary = set(spam_words) | set(ham_words)
    return {
        "spam_prior": spam_count / len(labels),
        "ham_prior": ham_count / len(labels),
        "spam_words": spam_words,
        "ham_words": ham_words,
        "vocab_size": len(vocabulary),
        "total_spam_words": sum(spam_words.values()),
        "total_ham_words": sum(ham_words.values()),
    }


def predict(email, model):
    tokens = tokenize(email)
    spam_score = math.log(model["spam_prior"])
    ham_score = math.log(model["ham_prior"])
    vocab_size = model["vocab_size"]
    total_spam = model["total_spam_words"]
    total_ham = model["total_ham_words"]

    for token in tokens:
        spam_score += math.log((model["spam_words"].get(token, 0) + 1) / (total_spam + vocab_size))
        ham_score += math.log((model["ham_words"].get(token, 0) + 1) / (total_ham + vocab_size))

    return 1 if spam_score > ham_score else 0


model = train_naive_bayes(emails, labels)
new_email = "microsft office free trial click here"
result = predict(new_email, model)
print("Spam" if result == 1 else "Not Spam")