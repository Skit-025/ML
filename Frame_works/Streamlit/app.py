import streamlit as  st
import pandas as pd
import numpy as np

# Trial
st.title('Hello streamlit app')

#Write a simple line
st.write('This is a simple line in streamlit')

# Let streamlit display a dataframe
df=pd.DataFrame({
    'Name':['Aditya','Harry','Krish'],
    'Age':[19,28,34],
    'City':['Damanjodi','Bangalore','Hyderabad']
})

# Display the dataframe

st.write(df)

# Line chart
chart_data=pd.DataFrame(
np.random.randn(20,3),columns=['A','B','C']
)
st.write(chart_data)
st.line_chart(chart_data)