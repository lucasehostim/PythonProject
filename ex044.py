valor = float(input('Preço das compras R$: '))
valor2 = valor
escolha = int(input(('''FORMAS DE PAGAMENTO:
[ 1 ] à vista dinheiro/cheque
[ 2 ] à vista no cartão
[ 3 ] 2x no cartão
[ 4 ] 3x ou mais no cartão
Qual é a opção? ''')))
if escolha == 1:
    valor2 = valor - valor * 10 /100
if escolha == 2:
    valor2 = valor - valor * 5 / 100
if escolha == 3:
    parcela = valor / 2
    print(f'Sua compra será parcelada em 2x de R${parcela:.2f} SEM JUROS')
if escolha == 4:
    parcela = int(input('Digite o número de parcelas: '))
    valor2 = valor + valor * 20 / 100
    aumento = valor2 / parcela
    print(f'Sua compra será parcelada em {parcela}x de R$ R${aumento:.2f} COM JUROS')
print(f'Sua compra de R${valor:.2f} vai custar R${valor2:.2f} no final')