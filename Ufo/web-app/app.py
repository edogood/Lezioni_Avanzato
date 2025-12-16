import streamlit as st
st.set_page_config(page_title="App di Prova per ML", page_icon=":smiley:", layout="wide")
st.title("Benvenuto nella mia App di Prova per Machine Learning!")
st.write("""Questa è un'applicazione di esempio per dimostrare le funzionalità di Streamlit.

         Fornisci:
         - tempo in secondi
         - latitudine
         - longitudine""")

col1, col2, col3, _ , _, _ = st.columns(6)

with col1:
    time = st.number_input("Inserisci il tempo in secondi", min_value=60.0, value=1000.0)

with col2:
    latitude = st.number_input("Inserisci la latitudine", min_value=-90.0, max_value=90.0, value=45.0)

with col3:
    longitude = st.number_input("Inserisci la longitudine", min_value=-180.0, max_value=180.0, value=9.0)
    
if st.button("Predici"):
    with open(r"C:\Users\EdoardoBuono\OneDrive - ITS Incom\Documents\Python\Ufo\ufo_model.pkl", "rb") as f:
        import pickle
        model = pickle.load(f)
        st.balloons()
        st.snow()
        prediction = model.predict([[time, latitude, longitude]])
        st.write(f"Previsione: {prediction[0]}")