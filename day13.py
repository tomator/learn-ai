from models import Article
a = Article("Transformer 详解", "arXiv")
b = Article("大话西游", "星爷")
print(a.describe())
print(b.describe())