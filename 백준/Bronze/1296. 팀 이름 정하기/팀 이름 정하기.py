# ((L+O) × (L+V) × (L+E) × (O+V) × (O+E) × (V+E)) % 100

name = input()
n = int(input())
team = []
score = [-1,"."]
for i in range(n):
    team.append(input())
team.sort()

for i in team:
    tmp = name + i
    L = tmp.count("L")
    O = tmp.count("O") 
    V = tmp.count("V") 
    E = tmp.count("E")
    sco = ((L+O) * (L+V) * (L+E) * (O+V) * (O+E) * (V+E)) % 100
    if sco > score[0]:
        score = [sco,i]

print(score[1])