# Aprimore o exercício da ContaBancária, aplicando conceitos de encapsulamento.
"""
# _id
# _titular
- __saldo
- __hash
+ @nome
+ validar_senha(chave)
+ pede_senha()
+ sacar(valor, chave)
+ depositar(valor)
"""

from classes032 import *

def main():
    cc = ContaBancaria(1010, "Jefferson Campos", 1200)
    cc.sacar(8000)
    cc.depositar(500)
    cc.nome = "Jefferson Meireles"

    print(cc)

if __name__ == "__main__":
    main()