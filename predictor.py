import re
from collections import defaultdict, Counter


class Predictor:
    def __init__(self):
        self.word_counts = Counter()
        self.bigram_counts = defaultdict(lambda: Counter())

    def reset(self):
        self.word_counts = Counter()
        self.bigram_counts = defaultdict(lambda: Counter())

    def train_text(self, text):
        if not text:
            return

        words = self._tokenize(text)

        for i, word in enumerate(words):
            self.word_counts[word] += 1

            if i < len(words) - 1:
                w1, w2 = words[i], words[i + 1]
                self.bigram_counts[w1][w2] += 1

    def rebuild(self, text):
        self.reset()
        self.train_text(text)

    def _tokenize(self, text):
        if not text:
            return []
        return re.findall(r"\b\w+\b", text.lower())

    def get_suggestions(self, prefix):
        prefix = prefix.lower()

        return sorted(
            [w for w in self.word_counts if w.startswith(prefix)],
            key=lambda w: self.word_counts[w],
            reverse=True
        )[:5]

    def get_next_words(self, word):
        return self.bigram_counts[word]