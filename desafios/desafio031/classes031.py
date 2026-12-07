class Retangulo:
    def __init__(self, base=1, altura=1):
        self.base = base
        self.altura = altura

    @property
    def base(self):
        return self._base

    @base.setter
    def base(self, valor):
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            raise TypeError("A base deve ser um número!")

        if valor < 0:
            raise ValueError("A base não pode ser negativa!")

        self._base = valor

    @property
    def altura(self):
        return self._altura

    @altura.setter
    def altura(self, valor):
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            raise TypeError("A altura deve ser um número!")

        if valor < 0:
            raise ValueError("A altura não pode ser negativa!")

        self._altura = valor

    @property
    def area(self):
        return self._base * self._altura

    @property
    def medidas(self):
        return (
            f"Base = {self.base}\n"
            f"Altura = {self.altura}\n"
            f"Área = {self.area}"
        )

    @medidas.setter
    def medidas(self, valores):
        if not isinstance(valores, tuple):
            raise TypeError("Informe as medidas em uma tupla!")

        if len(valores) != 2:
            raise ValueError("Informe exatamente dois valores!")

        base, altura = valores

        # Validação das duas medidas
        for valor in valores:
            if isinstance(valor, bool) or not isinstance(valor, (int, float)):
                raise TypeError("As medidas devem ser numéricas!")

            if valor < 0:
                raise ValueError("As medidas não podem ser negativas!")

        self.base = base
        self.altura = altura
