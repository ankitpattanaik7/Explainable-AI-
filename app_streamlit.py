import streamlit as st
import requests

st.title('Heart Disease Prediction')

with st.form('heart_form'):
    age = st.number_input('Age', min_value=1, max_value=120, value=50)
    sex = st.selectbox('Sex', ['Male', 'Female'])
    cp = st.text_input('Chest Pain Type', 'typical angina')
    trestbps = st.number_input('Resting Blood Pressure', value=120)
    chol = st.number_input('Cholesterol', value=200)
    fbs = st.selectbox('Fasting Blood Sugar', ['TRUE', 'FALSE'])
    restecg = st.text_input('Rest ECG', 'normal')
    thalch = st.number_input('Max Heart Rate', value=150)
    exang = st.selectbox('Exercise Induced Angina', ['TRUE', 'FALSE'])
    oldpeak = st.number_input('Oldpeak', value=1.0, format="%f")
    slope = st.text_input('Slope', 'upsloping')
    ca = st.number_input('CA', value=0)
    thal = st.text_input('Thal', 'normal')
    submitted = st.form_submit_button('Predict')

if submitted:
    data = {
        'age': age,
        'sex': sex,
        'cp': cp,
        'trestbps': trestbps,
        'chol': chol,
        'fbs': fbs,
        'restecg': restecg,
        'thalch': thalch,
        'exang': exang,
        'oldpeak': oldpeak,
        'slope': slope,
        'ca': ca,
        'thal': thal
    }
    try:
        response = requests.post('http://localhost:5000/predict', json=data)
        res = response.json()
        if res.get('prediction') is None or res.get('probability') is None:
            error_msg = res.get('error', 'Unknown error from backend.')
            st.error(f"Prediction failed. Backend error: {error_msg}")
            if 'traceback' in res:
                st.expander('Show backend traceback').write(res['traceback'])
        else:
            st.markdown(f"**Prediction:** {res['prediction']} (Probability: {res['probability']:.2f})")
            st.markdown('**LIME Explanation:**')
            st.json(res['lime'])
            st.markdown('**SHAP Explanation:**')
            st.json(res['shap'])
    except Exception as e:
        st.error(f'Error: {e}')
