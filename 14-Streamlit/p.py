import streamlit as st # pyright: ignore[reportMissingImports]
import pandas as pd
import numpy as np

st.title("WELCOME")

st.write("This is my text")

df = pd.DataFrame({ 
    'First Column' : [1,23,4,5,6,1],
    'Second Column' : [3,4,5,6,7,0]
})

st.write("This is my text")
st.write(df)

chart_data=pd.DataFrame(
    np.random.randn(20,3),columns=['a','b','c']
)
st.line_chart(chart_data)


name = st.text_input("Enter you name")

if name:
    st.write(f"Here is your {name}")

age = st.slider("Select you age",0,50,25)


st.write(f"Your age is {age}.")
options = ['A','B','C','D']

c = st.selectbox("Choose your option",options)

st.write(f"Selected option is {c}")


