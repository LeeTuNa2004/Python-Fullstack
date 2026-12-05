import streamlit as st

animal = st.form("my_animal")

sound = st.selectbox("Sound like", ["meow", "woof", "squeak", "tweet"])

submit = animal.form_submit_button(f"Say it with {sound}!")
sentence = animal.text_input("Your sentence: ", 'Where\'s the tuna')
say_it = sentence.rstrip(".,!?") + f", {sound}!"

if submit:
    animal.subheader(say_it)
else:
    animal.subheader("&nbsp;")
