from hashlib import sha256


class ContaBancaria:
    """
Cria uma conta bancária e permite fazer saques e depósitos
    """
    def __init__(self, id:int, nome:str = None, saldo:float = 0, chave:str = None):
        self._id = id # protegido (#)
        self._titular = nome # protegido (#)
        self.__saldo = saldo # privado (-)
        if chave is None:
            chave = self.pede_senha()
        self.__hash = sha256(chave.encode()).hexdigest()
        print(f'\nConta {self._id} criada com sucesso! O saldo atual da conta é de R$ {self.__saldo:.2f}')

    
    def pede_senha(self):
        from pwinput import pwinput
        while True:
            senha = str(pwinput("Senha: ")).strip()
            if len(senha) < 6:
                break
            return senha


    def validar_senha(self, chave):
        usuario = sha256(chave.encode()).hexdigest()
        if usuario == self.__hash:
            return True
        else:
            return False

        
    def __str__(self):
        return f"A conta bancária {self._id} de {self._titular} tem R${self.__saldo:.2f} de saldo"


    def depositar(self, valor):
        self.__saldo += valor
        print(f"DEPÓSITO R${valor:.2f} na conta {self._id} autorizado.")


    def sacar(self, valor:float, chave:str = None):
        if chave is None:
            chave = self.pede_senha()

        if self.validar_senha(chave):
            if valor > self.__saldo:
                print(f"SAQUE NEGADO!")
                print(f"Saque no valor de R${valor:.2f} NEGADO devido ao SALDO INSUFICIENTE.")
            else:
                print(f"Saque de R${valor:.2f} da conta {self._id} autorizado.")
                self.__saldo -= valor
        else:
            print(f"Senha incorreta. Saque negado!")


    @property
    def nome(self):
        return self._titular


    @nome.setter
    def nome(self, novonome:str = None):
        chave = self.pede_senha()

        if self.validar_senha(chave):
            if len(novonome) >= 5:
                self._titular = novonome
                print("Alteração de nome do titular concluída!")
        else: 
            print("Senha incorreta. Não foi possível alterar o nome do titular!")