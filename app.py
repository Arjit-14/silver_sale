import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import geopandas as gpd

st.header("silver price")

weight = st.number_input("Enter silver weight in grams",  0, 100000)
pricePerGram = st.slider("Enter Current silver price per gram in rupee",  0.0, 100000.0, 100.0)

currency = st.radio("Choose any currency", ("USD", "INR"))

if currency == "USD":
    totalCost = weight * pricePerGram
    totalCost = totalCost * 91
else:
    totalCost = weight * pricePerGram

st.write(totalCost)


df = pd.read_csv("dataset/historical_silver_price.csv")

st.header("Analyse silver price trends")

filter = st.selectbox("Choose price range per kg", ("≤ 20,000 INR per kg", "Between 20,000 and 30,000 INR per kg", "≥ 30,000 INR per kg"))

if(filter == "≤ 20,000 INR per kg"):
    df[df["Silver_Price_INR_per_kg"] <= 20000]
elif(filter == "Between 20,000 and 30,000 INR per kg"):
    df[ (df["Silver_Price_INR_per_kg"] > 20000) & (df["Silver_Price_INR_per_kg"] < 30000)]
elif(filter == "≥ 30,000 INR per kg"):
    df[df["Silver_Price_INR_per_kg"] >= 30000]

# st.dataframe(df)

# fig = plt.figure(figsize=(10,10))

# st.line_chart(
#     df,
#     x=df["Month"],
#     y=df["Silver_Price_INR_per_kg"],
#     x_label="Month",
#     y_label="Price"
#     )

# plt.show()



# fig = plt.figure(figsize=(4,4))


st.header("State wise Silver Purchase")

df1 = pd.read_csv("dataset/state_wise_silver_purchased_kg.csv")

st.write(df1)


st.header("Top 5 states purchasing silver are:")

df_sort = df1.sort_values(by="Silver_Purchased_kg", ascending=False)
st.write(df_sort.head(5))


st.header("Karnatka monthly silver sales")

df2 = pd.DataFrame(
    [["jan", 100], ["feb", 100], ["mar", 100], ["jan", 100], ["jan", 100], ["jan", 100], ["jan", 100], ["jan", 100]],
    columns=["Month", "Monthly Sales"]
)
st.write(df2)
