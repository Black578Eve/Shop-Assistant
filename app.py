import streamlit as st
from sklearn.tree import DecisionTreeClassifier

st.title("Will this customer BUY?")
st.write("My first deployed ML model - @Black578Eve")

X = [[10,5],[2,1],[15,8],[1,0],[20,10],[3,2],[12,6],[4,1],[18,9],[5,3]]
y = [1,0,1,0,1,0,1,0,1,0]

model = DecisionTreeClassifier()
model.fit(X, y)

minutes = st.slider("Minutes spent", 0, 30, 10)
clicks = st.slider("Number of clicks", 0, 15, 5)

if st.button("Predict"):
    result = model.predict([[minutes, clicks]])[0]
    if result == 1:
        st.success("This customer WILL BUY")
    else:
        st.error("This customer will NOT buy")