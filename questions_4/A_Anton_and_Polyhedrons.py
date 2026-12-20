n = int(input())
count = 0
for i in range(n):
    x = input()

    if x=="Tetrahedron":
        count += 4
    elif x=="Cube":
        count += 6
    elif x=="Octahedron":
        count += 8
    elif x=="Dodecahedron":
        count +=12
    else:
        count += 20

print(count)