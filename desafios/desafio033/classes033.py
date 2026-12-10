# Implemente a seguinte estrutura de diagrama de classes:
"""
Pessoa (abstract)
-----------------
# _nome
# _nascimento
+ @nascimento
+ @idade

Aluno
------------------
+ cursos_oficiais
# _curso
+ @curso
------------------
+ add_curso(curso)
"""
from abc import ABC
from datetime import date

class Pessoa(ABC):

    def __init__(self, nome, nasc):
        self._nome = nome
        self._nascimento = None
        self.nascimento = nasc

        
    @property
    def nascimento(self):
        return self._nascimento


    @nascimento.setter
    def nascimento(self, ano):
        if 1900 <= ano <= date.today().year:
            self._nascimento = ano
        else:
            raise ValueError(f"Ano {ano} é inválido.")


    @property
    def idade(self):
        return date.today().year - self._nascimento


    @idade.setter
    def idade(self, valor):
        raise PermissionError("Você não pode alterar a idade. Faça a alteração no ano de nascimento. ") 


class Aluno(Pessoa):

    cursos_oficiais = ["ADM", "ADS", "ENG", "CONT", "TI"]

    def __init__(self, nome:str, nasc:int, curso:str):
        super().__init__(nome, nasc)
        self._curso = None
        self.curso = curso


    @property
    def curso(self):
        return self._curso


    @curso.setter
    def curso(self, curso):
        if curso in Aluno.cursos_oficiais:
            self._curso = curso
        else:
            self._curso = None
            raise ValueError("Esse curso não está na lista de cursos oficiais. Você pode adicioná-lo na lista para poder selecioná-lo.")


    def add_curso(self, curso:str):

        curso = curso.strip().upper()

        if curso in Aluno.cursos_oficiais:
            raise ValueError("Esse curso já faz parte da lista de cursos oficiais.")

        if 3 <= len(curso) <= 5:
            Aluno.cursos_oficiais.append(curso)
        else:
            raise ValueError(f"Nome {curso} está fora do padrão para Cursos.")
        