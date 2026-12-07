class Jogo:
    def __init__(self, nome, plataformas, genero, ano, comprado=False): 

        self._nome = self._validae_string(nome, "nome")
        self._plataformas = self._validae_lista(plataformas, "plataformas")
        self._genero = self._validae_string(genero, "genero")
        self._ano = self._validae_int(ano, "ano")
        
        # Atributos de controle
        self.partidas = 0
        self._tempo_jogado = 0
        self.jogando = False
        self._comprado = self._validae_bool(comprado, "comprado")



    @staticmethod
    def _validae_string(valor, nome_atributo):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError(f"O atributo {nome_atributo} deve ser um texto não vazio.")
        return valor.strip()
    @staticmethod
    def _validae_int(valor, nome_atributo):
        if type(valor) is not int or valor <= 0:
            raise ValueError(f"O atributo {nome_atributo} deve ser um número inteiro positivo.")
        return valor
    @staticmethod
    def _validae_bool(valor, nome_atributo):
        if type(valor) is not bool:
            raise ValueError(f"O atributo {nome_atributo} deve ser verdadeiro ou falso.")
        return valor
    @staticmethod
    def _validae_lista(valor, nome_atributo):
        if not isinstance(valor, list) or not valor:
            raise ValueError(f"O atributo {nome_atributo} deve ser uma lista não vazia.")
        validadas = []
        for item in valor:
            if not isinstance(item, str) or not item.strip():
                raise ValueError(f"Cada item de {nome_atributo} deve ser um texto não vazio.")
            validadas.append(item.strip())
        return validadas
    @staticmethod
    def _validae_tempo(valor, comprado):
        if type(valor) is not int or valor < 0:
            raise ValueError("O atributo tempo jogado deve ser um número inteiro de minutos maior ou igual a zero.")
        if comprado == False and valor > 0:
            raise ValueError("Só é possível ter tempo jogado se o jogo foi comprado.")
        return valor
    # Propriedades de leitura (@property)
    @property
    def nome(self):
        return self._nome

    @property
    def plataformas(self):
        return self._plataformas

    @property
    def genero(self):
        return self._genero

    @property
    def tempo_jogado(self):
        return self._tempo_jogado
    
    @property
    def ano(self):
        return self._ano

    @property
    def comprado(self):
        return self._comprado
    
    #=========================================================================================#

    def __str__(self):
        horas = self.tempo_jogado // 60
        minutos = self.tempo_jogado % 60
        plataformas = ", ".join(self._plataformas)
        situacao = "Comprado" if self._comprado else "Não comprado"
        return (f"{self._nome} - {plataformas} ({self._genero}) - {horas:02d}h{minutos:02d} - {situacao}")

    
    #=========================================================================================#
    # Métodos de exibição de atributos   
    def mostrar_nome(self):
        print(f"Nome do jogo: {self._nome}.")    
        
    def mostrar_plataformas(self):
        print(f"Plataformas: {', '.join(self._plataformas)}.")
        
    def mostrar_genero(self):
        print(f"Gênero: {self._genero}.")
    
    def mostrar_tempo_jogado(self):
        horas = self._tempo_jogado // 60
        minutos = self._tempo_jogado % 60
        print(f"Tempo jogado: {horas:02d}h{minutos:02d}.")
    
    def mostrar_ano(self):
        print(f"Ano de lançamento: {self._ano}.")

    def mostrar_comprado(self):
        print(f"Comprado: {'Sim' if self._comprado else 'Não'}")
        
    # Método para mostrar todas as informações
    def mostrar_detalhe(self):
        self.mostrar_nome()
        self.mostrar_plataformas()
        self.mostrar_genero()
        self.mostrar_tempo_jogado()
        self.mostrar_ano()
        self.mostrar_comprado()
        print(f"Jogando: {'Sim' if self.jogando else 'Não'}")
        print(f"Partidas: {self.partidas}")
    #=========================================================================================#    

    def jogar(self):
        if self._comprado == False:
            print(f"O jogo {self._nome} não foi comprado.")
            return

        # Verifica se o jogo NÃO está sendo jogado.
        if self.jogando == False:
            self.jogando = True # modifica o atributo.
            self.partidas += 1 # incrementa o contador de partidas.
            print(f"Jogando: {self._nome}.")

        else:
            print(f"O jogo {self._nome} já está sendo jogado.") # Se já estiver jogando, não inicia outra partida.
    
    
    # Método que pausa a partida.        
    def parar_jogo(self):
         # Verifica se o jogo está sendo jogado.
        if self.jogando == True:
            self.jogando = False
            print(f"A partida de {self._nome} foi pausada.")

        else:
            print("Nenhum jogo está sendo jogado.") # Não altera o estado se o jogo já estiver parado.

    def devolver(self):
        if self._comprado == False:
            print(f"O jogo {self._nome} não foi comprado.")
            return False
        if self._tempo_jogado >= 120:
            print(f"O jogo {self._nome} não pode ser devolvido. Tempo jogado igual ou maior que 2 horas.")
            return False
        self._comprado = False
        self._tempo_jogado = 0
        self.jogando = False
        print(f"O jogo {self._nome} foi devolvido.")
        return True

    # Métodos de Alterações
    
    def alterar_nome(self, novo_nome):
        self._nome = self._validae_string(novo_nome, "nome")
        print(f"Nome atualizado para: {self._nome}")

    def alterar_plataformas(self, novas_plataformas):
        self._plataformas = self._validae_lista(novas_plataformas, "plataformas")
        print(f"Plataformas atualizadas para: {', '.join(self._plataformas)}")

    def alterar_genero(self, novo_genero):
        self._genero = self._validae_string(novo_genero, "gênero")
        print(f"Gênero atualizado para: {self._genero}")  

    def alterar_tempo_jogado(self, novo_tempo):
        self._tempo_jogado = self._validae_tempo(novo_tempo, self._comprado)
        horas = self._tempo_jogado // 60
        minutos = self._tempo_jogado % 60
        print(f"Tempo jogado atualizado para: {horas:02d}h{minutos:02d}.")  

    def alterar_ano(self, novo_ano):
        self._ano = self._validae_int(novo_ano, "ano")
        print(f"Ano de lançamento atualizado para: {self._ano}") 
    #=========================================================================================#       

    @staticmethod
    def _normalizar(texto):
        return texto.strip().lower()

    def verificar_duplicidade(self, jogo):
        if not isinstance(jogo, Jogo):
            raise ValueError("O objeto comparado deve ser uma instância da classe Jogo.")

        if (
            self._normalizar(self.nome) == self._normalizar(jogo.nome) and
            sorted(self._normalizar(p) for p in self.plataformas) == sorted(self._normalizar(p) for p in jogo.plataformas) and
            self._normalizar(self.genero) == self._normalizar(jogo.genero) and
            self.ano == jogo.ano
        ):
            return True
        return False
