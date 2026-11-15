def notas(*num, sit=False):
    maior = 0
    menor = 99999999
    count = 0
    totalcount = 0
    for n in num:
        totalcount += n
        count += 1
        if n > maior:
            maior = n
        if n < menor:
            menor = n
    media = totalcount / count
    dic = {'total': count, 'maior': maior, 'menor': menor, 'media': media}
    if sit == True:
        if media >= 7:
            dic['Situação'] = 'boa'
        if media <7:
            dic['Situação'] = 'ruim'
    return dic


resp = notas(5.5, 2.5, 1.5,sit=True)
print(resp)