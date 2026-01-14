class Mashina:
    def __init__(self, rang, model, tezlik):
        self.rang = rang
        self.model = model
        self.tezlik = tezlik
gentra = Mashina("qora","Gentra",200)
damas = Mashina("oq","Damas",140)
bmw = Mashina("qora","BMW M5",300)

print(f"Gentraning rangi: {gentra.rang}")
print(f"Gentraning modeli: {gentra.model}")
print(f"Gentraning tezligi: {gentra.tezlik}")
print("-"*20)
print(f"Damasning randi: {damas.rang}")
print(f"Damasning modeli: {damas.model}")
print(f"Damasning tezligi: {damas.tezlik}")
print("-"*20)
print(f"BMWning randi: {bmw.rang}")
print(f"BMWning modeli: {bmw.model}")
print(f"BMWning tezligi: {bmw.tezlik}")