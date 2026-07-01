import streamlit as st
import pandas as pd
import numpy as np

st.title('Exploring Streamlit')

# Creating a text box
name=st.text_input('Enter your name: ')

# Creating a slider
age=st.slider("Select your age",0,100,25)
if age is not None:
    st.write(f'You selected age to {age}')
if name :
    st.write(f'Hello!! \t {name} \n welcome')

# dropbox/select box
options=['Python','Java','Cpp','Java script']
choice=st.selectbox("Enter your favorite Language",options)

if choice is not None:
    st.write(f"You choose {choice} as your favorite language")

df=pd.DataFrame({
    'Name':['Aditya','Harry','Krish'],
    'Age':[19,28,34],
    'City':['Damanjodi','Bangalore','Hyderabad']
})
df.to_csv('sample.csv')
# File upload
upload_file=st.file_uploader("Select a csv file",type='csv')
if upload_file is not None:
    ddf=pd.read_csv('sample.csv')
    st.write(ddf)