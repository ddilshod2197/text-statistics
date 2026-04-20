class TextStatistics:
    def __init__(self, text):
        self.text = text

    def word_count(self):
        return len(self.text.split())

    def character_count(self):
        return len(self.text)

    def unique_word_count(self):
        return len(set(self.text.split()))

    def average_word_length(self):
        return self.character_count() / self.word_count()

    def most_common_word(self):
        words = self.text.split()
        word_count = {}
        for word in words:
            word = word.lower()
            if word in word_count:
                word_count[word] += 1
            else:
                word_count[word] = 1
        return max(word_count, key=word_count.get)

    def text_statistics(self):
        print(f"Sozlar soni: {self.word_count()}")
        print(f"Harflar soni: {self.character_count()}")
        print(f"Yagona so'zlar soni: {self.unique_word_count()}")
        print(f"O'rta so'z uzunligi: {self.average_word_length()}")
        print(f"Eng ko'p uchraydigan so'z: {self.most_common_word()}")


text = "Bu matn uchun statistika chiqarish kerak. Matn statistikasi chiqarish uchun klass yaratamiz."
statistics = TextStatistics(text)
statistics.text_statistics()
