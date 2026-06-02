# float → utiliza ponto flutuante binário (base 2)
# muito rápido
# suportado diretamente pelo hardware do computador

print(0.1 + 0.2) # 0.30000000000000004

# decimal → utiliza ponto flutuante decimal (base 10)
from decimal import Decimal

print(Decimal('0.1') + Decimal('0.2')) # 0.3
# sem erro de representação

#precisão exata para números decimais
print(Decimal('0.1') + Decimal('0.1') + Decimal('0.1') - Decimal('0.3')) # 0
print(0.1 + 0.1 + 0.1 - 0.3) # 5.551115123125783e-17

from decimal import getcontext

getcontext().prec = 50 # altera a precisão