class Article:
    def __init__(self, title, source):
        self.title = title
        self.source = source
    def describe(self):
        if __name__ == "__main__":
            print("object Article __main__")
        else:
            print("object Artice import")
        return f"《{self.title}》 来自 {self.source}"