from model.model import Model

def main():
    m = Model()
    m.buildgraph(350)
    sol, punteggio = m.best_path('GA', 4)
    for el in sol:
        print(el)
    print(punteggio)


main()