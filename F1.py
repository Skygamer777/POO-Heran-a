class Piloto:
    def __init__(self, nome, numero, equipe):
        self.nome = nome
        self.numero = numero
        self.equipe = equipe
        self.pontos = 0

    def marcar_pontos(self, pontos):
        self.pontos += pontos

    def mostrar_info(self):
        print(f"Piloto: {self.nome}")
        print(f"Número: {self.numero}")
        print(f"Equipe: {self.equipe}")
        print(f"Pontos: {self.pontos}")


class PilotoReserva(Piloto):
    def __init__(self, nome, numero, equipe, experiencia):
        super().__init__(nome, numero, equipe)
        self.experiencia = experiencia

    def mostrar_info(self):
        super().mostrar_info()
        print(f"Experiência: {self.experiencia}")


class CarroF1:
    def __init__(self, modelo, equipe, velocidade_maxima):
        self.modelo = modelo
        self.equipe = equipe
        self.velocidade_maxima = velocidade_maxima
        self.velocidade_atual = 0




































































































































































    def acelerar(self, velocidade):
        self.velocidade_atual += velocidade

        if self.velocidade_atual > self.velocidade_maxima:
            self.velocidade_atual = self.velocidade_maxima

        print(f"O carro está a {self.velocidade_atual} km/h.")

    def frear(self, velocidade):
        self.velocidade_atual -= velocidade

        if self.velocidade_atual < 0:
            self.velocidade_atual = 0

        print(f"O carro reduziu para {self.velocidade_atual} km/h.")


class Equipe:
    def __init__(self, nome, pais):
        self.nome = nome
        self.pais = pais
        self.pilotos = []

    def adicionar_piloto(self, piloto):
        self.pilotos.append(piloto)

    def mostrar_equipe(self):
        print(f"\nEquipe: {self.nome}")
        print(f"País: {self.pais}")

        print("Pilotos:")
        for piloto in self.pilotos:
            print(f"- {piloto.nome} | {piloto.pontos} pontos")


# Criando uma equipe
equipe = Equipe("Scuderia Ferrari", "Itália")

# Criando pilotos
piloto1 = Piloto("Charles Leclerc", 16, "Ferrari")
piloto2 = Piloto("Lewis Hamilton", 44, "Ferrari")

# Adicionando pilotos à equipe
equipe.adicionar_piloto(piloto1)
equipe.adicionar_piloto(piloto2)

# Pontuação
piloto1.marcar_pontos(25)
piloto2.marcar_pontos(18)

# Criando um carro
carro = CarroF1("SF-25", "Ferrari", 350)

# Testando o carro
carro.acelerar(200)
carro.acelerar(150)
carro.frear(100)

# Mostrando informações
print("\n--- PILOTOS ---")
piloto1.mostrar_info()

print()
piloto2.mostrar_info()

print("\n--- EQUIPE ---")
equipe.mostrar_equipe()
