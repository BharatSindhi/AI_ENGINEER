def generateTable(n):
    table = ""
    for i in range(1, 11):
        table += f"{n} X {i} = {n*i}\n"
    
    with open(f"D:\python\chapter_9\tables/D:\python\chapter_9\tables\table_{n}.txt", "w") as f:
        f.write(table)




for i in range(2, 21):
    generateTable(i)