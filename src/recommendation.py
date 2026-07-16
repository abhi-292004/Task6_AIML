import pandas as pd


def save_recommendations(recommendations):

    df = pd.DataFrame(recommendations)

    df.to_csv(
        "outputs/recommendation_results.csv",
        index=False
    )

    return df


def print_recommendations(df):

    print("=" * 50)

    print(df)

    print("=" * 50)