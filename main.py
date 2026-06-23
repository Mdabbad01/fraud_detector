from src.data_loader import load_data
from src.preprocessing import preprocess_data
from src.train_model import train_model
from src.random_forest import train_random_forest
from src.evaluate import evaluate_model

def main():

    df = load_data("data/creditcard.csv")

    X_train, X_test, y_train, y_test, scaler = preprocess_data(df)

    print("\n========== LOGISTIC REGRESSION ==========")

    lr_model = train_model(X_train, y_train)

    evaluate_model(
        lr_model,
        X_test,
        y_test
    )

    print("\n========== RANDOM FOREST ==========")

    rf_model = train_random_forest(
        X_train,
        y_train
    )

    evaluate_model(
        rf_model,
        X_test,
        y_test
    )

if __name__ == "__main__":
    main()