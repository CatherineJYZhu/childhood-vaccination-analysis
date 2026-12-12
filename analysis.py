def proportion_of_region():
    import pandas as pd
    df = pd.read_csv("assets/NISPUF17.csv")
    empty_dict = {}
    empty_dict["Northeast"] = len(df[df["CEN_REG"] == 1]) / len(df)
    empty_dict["Midwest"] = (df["CEN_REG"] == 2).sum() / len(df)
    empty_dict["South"] = (df["CEN_REG"] == 3).sum() / len(df)
    empty_dict["West"] = (df["CEN_REG"] == 4).sum() / len(df)
    return empty_dict


def average_influenza_doses_by_age():
    import pandas as pd
    df = pd.read_csv("assets/NISPUF17.csv")
    A = df[df["AGEGRP"] == 1]["P_NUMFLU"].mean()
    B = df[df["AGEGRP"] == 2]["P_NUMFLU"].mean()
    C = df[df["AGEGRP"] == 3]["P_NUMFLU"].mean()
    return (A, B, C)


def influenza_by_region():
    import pandas as pd
    df = pd.read_csv("assets/NISPUF17.csv")
    Northeast = df[df["CEN_REG"] == 1]
    Midwest = df[df["CEN_REG"] == 2]
    South = df[df["CEN_REG"] == 3]
    West = df[df["CEN_REG"] == 4]
    empty_dict = {}
    empty_dict["Northeast"] = (
        (Northeast["P_NUMFLU"] >= 1).sum() / (Northeast["P_NUMFLU"] == 0).sum()
    )
    empty_dict["Midwest"] = (
        (Midwest["P_NUMFLU"] >= 1).sum() / (Midwest["P_NUMFLU"] == 0).sum()
    )
    empty_dict["South"] = (
        (South["P_NUMFLU"] >= 1).sum() / (South["P_NUMFLU"] == 0).sum()
    )
    empty_dict["West"] = (
        (West["P_NUMFLU"] >= 1).sum() / (West["P_NUMFLU"] == 0).sum()
    )
    return empty_dict


def corr_influenza_hepatitis_a():
    import scipy.stats as stats
    import numpy as np
    import pandas as pd
    df = pd.read_csv("assets/NISPUF17.csv")
    df = df.loc[:, ["P_NUMFLU", "P_NUMHEA"]]
    df = df.dropna()
    corr, pval = stats.pearsonr(df["P_NUMFLU"], df["P_NUMHEA"])
    return corr
