from decimal import Decimal, getcontext

getcontext().prec = 80

D = Decimal

a = D(3).sqrt() / 2
s = D(1) / 2

for i in range(64):
  old_a = a

  s = s / (2 * (1 + old_a)).sqrt()
  a = ((1 + old_a) / 2).sqrt()

N = 110680464442257309696

pi_approx = D(N) * s

print("近似値 =", pi_approx)
