# CONJUNTO

conjunto_a = {1,2,3,4}
conjunto_b = {3,4,5,6}

# união (juntar os dois conjuntos)
uniao = conjunto_a | conjunto_b
print(uniao)

# intersecção (elementos em comum)
inter = conjunto_a & conjunto_b
print(inter)

# diferença (elementos que estao no A e n no B)
dif = conjunto_a - conjunto_b
print(dif)

# diferença simetrica (o que estiver em ambos n será exibido)
dif_sim = conjunto_a ^ conjunto_b
print(dif_sim)
