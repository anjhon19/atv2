import streamlit as st
import random
import datetime

st.write('SORTEADOR DE NOMES')

nomes = ['Ana', 'Fernanda', 'Paula', 'Juliana', 'Henrique']

if st.button('Sortear'):
sorteado = random.choices(nomes)

st.warning(sorteado)



# Sorteador de Nomes

