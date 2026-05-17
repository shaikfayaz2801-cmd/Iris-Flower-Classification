import streamlit as st
import pickle
st.set_page_config(
    page_title="Iris Flower Classification",
    page_icon="🌸",
    layout="wide"
)
with open("iris_model.pkl", "rb") as file:
    model = pickle.load(file)
st.markdown("""
<style>

/* Background */
.stApp {
    background-color: #0b1120;
    color: white;
}

/* Main Title */
.main-title {
    font-size: 55px;
    font-weight: bold;
    color: white;
}

.subtitle {
    font-size: 18px;
    color: #b0b8c5;
    margin-bottom: 30px;
}

/* Sidebar Card */
.about-card {
    background: linear-gradient(
        135deg,
        #1e3a8a,
        #2563eb
    );
    padding: 30px;
    border-radius: 25px;
    box-shadow: 0px 0px 25px rgba(37,99,235,0.5);
    border: 1px solid rgba(255,255,255,0.1);
    margin-bottom: 20px;
}

/* Prediction Card */
.result-card {
    background: linear-gradient(
        135deg,
        #064e3b,
        #166534
    );
    padding: 30px;
    border-radius: 20px;
    color: white;
    font-size: 30px;
    font-weight: bold;
    text-align: center;
    margin-top: 25px;
    box-shadow: 0px 0px 20px rgba(34,197,94,0.3);
}

/* Button */
.stButton > button {
    width: 100%;
    height: 75px;
    border-radius: 20px;
    border: none;
    font-size: 26px;
    font-weight: bold;
    color: white;
    background: linear-gradient(
        90deg,
        #ff4ecd,
        #7c3aed
    );
    box-shadow: 0 0 35px rgba(255,78,205,0.45);
}

.stButton > button:hover {
    transform: scale(1.02);
}

/* Inputs */
.stNumberInput input {
    border-radius: 15px !important;
    background-color: #1e293b !important;
    color: white !important;
    border: 1px solid #334155 !important;
    font-size: 18px !important;
}

/* Labels */
label {
    color: white !important;
    font-weight: bold !important;
}

</style>
""", unsafe_allow_html=True)
left, right = st.columns([1, 3])
with left:

    st.markdown(
        '<div class="about-card">',
        unsafe_allow_html=True
    )

    st.subheader("📘 About Project")

    st.write(
        "This Machine Learning project predicts "
        "**Iris flower species** using:"
    )

    st.markdown("""
    🔹 Sepal Length  
    🔹 Sepal Width  
    🔹 Petal Length  
    🔹 Petal Width
    """)

    st.write("### ⚙️ Algorithm Used")
    st.success("✔ KNN (K-Nearest Neighbors)")

    st.markdown(
        "</div>",
        unsafe_allow_html=True
    )
with right:

    st.markdown("""
    <div class="main-title">
        🌸 Iris Flower Classification
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="subtitle">
        Enter flower measurements below
    </div>
    """, unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:
        sepal_length = st.number_input(
            "Sepal Length (cm)",
            min_value=0.0,
            step=0.1
        )

        petal_length = st.number_input(
            "Petal Length (cm)",
            min_value=0.0,
            step=0.1
        )

    with c2:
        sepal_width = st.number_input(
            "Sepal Width (cm)",
            min_value=0.0,
            step=0.1
        )

        petal_width = st.number_input(
            "Petal Width (cm)",
            min_value=0.0,
            step=0.1
        )

    # Prediction
    if st.button("🌸 Predict Flower"):

        sample = [[
            sepal_length,
            sepal_width,
            petal_length,
            petal_width
        ]]

        prediction = model.predict(sample)

        flower_names = {
            0: "Setosa",
            1: "Versicolor",
            2: "Virginica"
        }

        flower = flower_names[prediction[0]]

        st.markdown(f"""
        <div class="result-card">
            🌼 Predicted Flower
            <br><br>
            {flower}
        </div>
        """, unsafe_allow_html=True)