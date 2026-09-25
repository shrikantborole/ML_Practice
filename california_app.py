import numpy as np
import joblib
import streamlit as st

obj= joblib.load("cal_mod.joblib")
st.success(obj)
cols=obj["cols"]
lst=[]
st.header("Prediction Model App")
for i in cols:
    v=st.number_input(f"Enter {i} value:")
    lst.append(v)
st.success(lst)
model=obj["m"]
if st.button("Click"):
    value=model.predict(np.array([lst]))
    st.success(value)
