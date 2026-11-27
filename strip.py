# WAP to Remove a given word from the list and strip it in the same time
def rem(l, word):
    n =[]
    for item in l:
        if word != item:
            n.append(item.strip(word))
    return n
l = ["Heloma", "Pratyush", "Hemsagar", "Hello", "He", "Samuka"]
print(rem(l, "He"))

# OR:-
def strip_word():
  l = ["Hello","Hemsagar","123He45","HEHE","Helome","Hehe", "HEHe"]
  n = []
  for item in l:
      n.append(item.strip("eH"))
  print(n)
strip_word()
