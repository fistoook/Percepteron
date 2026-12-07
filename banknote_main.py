from Banky import Banky
from Percy import Percy
from Alan import Alan

def main():
    banky = Banky()
    percy = Percy(4)
    alan = Alan()

    alan.initialize_dictionaries([percy])

    X_train, y_train = banky.get_training_data()

    percy.fit(X_train, y_train, alan.update_terminal)

    X_test, y_test = banky.get_testing_data()

    percy.test(X_test, y_test, alan.display_results)



if __name__ == "__main__":
    main()