
#1-masala

t = (1, 2, 3, 4, 5, 6)

juft = ()
toq = ()

for i in t:
    if i % 2 == 0:
        juft += (i,)
    else:
        toq += (i,)

print(juft)
print(toq)

#2-masala
t = ("nagap", "python", "dasturlash", "AI")

eng_uzini = ""
idx = 0

for i in range(len(t)):
    if type(t[i]) == str and len(t[i]) > len(eng_uzini):
        eng_uzini = t[i]
        idx = i

print(eng_uzini)
print(idx)

#3-masala
t1 = (1, 2, 3)
t2 = ('a', 'b', 'c')

result = ()

for i in range(len(t1)):
    result += (t1[i],)
    result += (t2[i],)

print(result)
