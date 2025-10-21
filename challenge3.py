repeat = {}
sentence = input("Enter your sentence (please write . in the end of your sentences) : ").lower().strip()
#لیست کامپریهنشن
sentence = [ s.strip() for s in sentence.split(".") if s.strip()]
print(sentence)
num_of_s = len(sentence)
print(f"there are {num_of_s} sentences")
words = " ".join(sentence).split()
num_of_w = len(words)
print(f"there are {num_of_w} words")
for word in words : 
  repeat[word] = repeat.get(word,0) + 1
print("word frequency")
for key,value in repeat.items() :
  print(f"there are {value} of {key}")
  