cost = float(input('Item cost: '))
discount = float(input('Discount percent: '))

cost_with_discount = cost * (100 - discount) / 100

print()
print('Cost with discount: ', cost_with_discount)
