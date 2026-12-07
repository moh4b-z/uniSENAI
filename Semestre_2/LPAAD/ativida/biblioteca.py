from jogo import Jogo
import csv

class Biblioteca:
    def __init__(self):
        self.jogos = []
        self.jogo_atual = None
        self.partidas = {}
        self.comprados = []
        self.lista_desejados = []

    def adicionar_jogo(self, jogo):
        if not isinstance(jogo, Jogo):
            raise ValueError("O objeto adicionado deve ser uma instância da classe Jogo.")
        if self.verificar_duplicidade(jogo):
            print(f"O jogo '{jogo.nome}' já está na biblioteca. Não será adicionado novamente.")
            return False
        self.jogos.append(jogo)
        self.partidas[jogo.nome] = 0
        self.jogo_atual = jogo 
        return True
    
    def remover_jogo(self, jogo):
        if jogo not in self.jogos:
            return False
        if self.jogo_atual is jogo:
            self.jogo_atual = None

        self.partidas.pop(jogo, None)
        self.jogos.remove(jogo)
        return True

    def jogar(self, jogo):
        if jogo not in self.jogos:
            print(f"O jogo '{jogo.nome}' não está na biblioteca.")
            return False
        if jogo.comprado == False:
            print(f"O jogo '{jogo.nome}' não foi comprado.")
            return False
        if self.jogo_atual is jogo:
            print(f"O jogo '{jogo.nome}' já está sendo jogado.")
            return False
        self.jogo_atual = jogo
        self.partidas[jogo.nome] += 1
        print(f"Jogando: {jogo.nome} - {', '.join(jogo.plataformas)}")
        return True
    
    def pausar(self):
        if self.jogo_atual is None:
            print(f"Nenhum jogo está sendo jogado.")
            return False
        print(f"Pausando: {self.jogo_atual.nome}")
        self.jogo_atual = None
        return True

    def devolver_jogo(self, jogo):
        if jogo not in self.jogos:
            print(f"O jogo '{jogo.nome}' não está na biblioteca.")
            return False
        if jogo.devolver():
            if self.jogo_atual is jogo:
                self.jogo_atual = None
            return True
        return False

    @staticmethod
    def _normalizar(texto):
        return texto.strip().lower()

    def verificar_duplicidade(self, jogo):
        if not isinstance(jogo, Jogo):
            raise ValueError("O objeto adicionado deve ser uma instância da classe Jogo.")

        for cadastrado in self.jogos:
            if cadastrado.verificar_duplicidade(jogo):
                return True
        return False

    def listar_jogos(self):
        for jogo in self.jogos:
            print(jogo)

    def mostrar_comprados(self):
        for jogo in self.comprados:
            print(jogo)

    def mostrar_lista_desejados(self):
        for jogo in self.lista_desejados:
            print(jogo)

    def filtra_por_nome(self, termo):
        termo = self._normalizar(termo)

        return [jogo for jogo in self.jogos 
                    if termo in self._normalizar(jogo.nome)]

    def filtra_por_plataforma(self, termo):
        termo = self._normalizar(termo)

        return [jogo for jogo in self.jogos 
                    if any(termo in self._normalizar(plataforma) for plataforma in jogo.plataformas)]

    def filtra_por_genero(self, termo):
        termo = self._normalizar(termo)

        return [jogo for jogo in self.jogos 
                    if termo in self._normalizar(jogo.genero)]
    
    def filtra_por_ano(self, ano):
        return [jogo for jogo in self.jogos if jogo.ano == ano]

    def filtra_por_tempo_jogado(self, min, max):
        minutos_min = min * 60
        minutos_max = max * 60

        return [jogo for jogo in self.jogos 
                if minutos_min <= jogo.tempo_jogado <= minutos_max]

    
    def exportar_csv(self, caminho):
        with open(caminho, 'w', encoding='utf-8', newline='') as arquivo:
            escrever = csv.writer(arquivo)
            cabecalho = ['nome', 'plataformas', 'genero', 'tempo_jogado', 'ano', 'comprado', 'partidas']
            escrever.writerow(cabecalho)
            for jogo in self.jogos:
                partidas = self.partidas.get(jogo.nome, 0)

                dados = [
                    jogo.nome,
                    ";".join(jogo.plataformas),
                    jogo.genero,
                    jogo.tempo_jogado,
                    jogo.ano,
                    1 if jogo.comprado else 0,
                    partidas
                ]

                escrever.writerow(dados)

    def importar_csv(self, caminho):
        with open(caminho, 'r', encoding='utf-8') as arquivo:
            ler = csv.DictReader(arquivo)
            for linha in ler:
                nome = linha['nome']
                plataformas = [plataforma.strip() for plataforma in linha['plataformas'].split(';') if plataforma.strip()]
                genero = linha['genero']
                tempo_jogado = int(linha['tempo_jogado'])
                ano = int(linha['ano'])
                comprado = int(linha['comprado']) == 1
                partidas = int(linha['partidas'])

                jogo = Jogo(nome, plataformas, genero, ano, comprado)
                if tempo_jogado > 0:
                    jogo.alterar_tempo_jogado(tempo_jogado)

                self.jogos.append(jogo)
                self.partidas[jogo.nome] = partidas
