import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def load_data(path):
    return pd.read_csv(path)

def clean_data(df):
    # Fill missing Age with median, Embarked with mode
    df['Age'].fillna(df['Age'].median(), inplace=True)
    df['Embarked'].fillna(df['Embarked'].mode()[0], inplace=True)
    return df

def plot_survival_by_sex(df):
    plt.figure(figsize=(6,4))
    sns.countplot(data=df, x='Sex', hue='Survived')
    plt.title('Survival Count by Sex')
    plt.savefig('notebooks/survival_by_sex.png')
    plt.close()

def plot_age_distribution(df):
    plt.figure(figsize=(8,4))
    sns.histplot(df['Age'], bins=20, kde=True)
    plt.title('Age Distribution')
    plt.savefig('notebooks/age_distribution.png')
    plt.close()

def plot_fare_boxplot(df):
    plt.figure(figsize=(6,4))
    sns.boxplot(x='Pclass', y='Fare', data=df)
    plt.title('Fare by Passenger Class')
    plt.savefig('notebooks/fare_by_pclass.png')
    plt.close()

def plot_correlation_heatmap(df):
    plt.figure(figsize=(8,6))
    sns.heatmap(df[['Age','Fare','SibSp','Parch','Survived']].corr(), annot=True, cmap='Blues')
    plt.title('Correlation Heatmap')
    plt.savefig('notebooks/correlation_heatmap.png')
    plt.close()

def run_eda_pipeline():
    df = load_data('data/titanic.csv')
    df = clean_data(df)
    plot_survival_by_sex(df)
    plot_age_distribution(df)
    plot_fare_boxplot(df)
    plot_correlation_heatmap(df)
    print("EDA plots saved in 'notebooks/' folder.")

if __name__ == "__main__":
    run_eda_pipeline()