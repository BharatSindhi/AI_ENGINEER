f = open("d:\\python\\chapter_9\\poems.txt")

content=f.read()
if("Twinkle" in content):
     print("the word twinkle is present in the content")

else:
     print("the word twinkle is present  not in the content")

f.close()
