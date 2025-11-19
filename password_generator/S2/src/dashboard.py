import streamlit as st 
from password_generator import PinPasswordGenerator , RandomPasswordGenerator , MemoriblePasswordGenerator



st.title("🔐 Password Generator")
password_type = st.radio("please select type of password " , ["pin password" , "random password" , "memorible password"])

if password_type == 'pin password':
    password_generator = PinPasswordGenerator()
    lenght = st.slider("choose length", 8, 32)
    st.write(password_generator.generate(lenght))

elif password_type == 'random password':
    password_generator = RandomPasswordGenerator()
    symbol_on = st.toggle("use symbols")
    number_on = st.toggle("use numbers")
    lenght = st.slider("choose length", 8, 32)
    st.write(password_generator.generate(lenght,number_on,symbol_on))

elif password_type == 'memorible password':
    password_generator = MemoriblePasswordGenerator()
    lenght = st.slider("choose length", 8, 32)
    separator = st.text_input("please enter your separator")
    st.write(password_generator.generate(lenght,separator))





