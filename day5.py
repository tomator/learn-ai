words = ["AI", "LLM", "AI", "RAG", 5]
count = {}
for w in words:
    print("count " + str(w) + " = " + str(count.get(w, 0)))
    count[w] = count.get(w, 0) + 1
print(count)              # {'AI': 2, 'LLM': 1, 'RAG': 1}