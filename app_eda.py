import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sb

def run_eda():
    # 데이터 불러오기
    df = pd.read_csv('./data/Car_Purchasing_Data.csv')

    st.text('이 데이터는 Car_Purchasing_Data.csv 데이터입니다.')

    radio_menu = ['데이터프레임', '기본통계']
    radio_choice = st.radio('선택하세요', radio_menu)
    if radio_choice == radio_menu[0] :
        st.dataframe(df)
    elif radio_choice == radio_menu[1] :
        st.dataframe(df.describe())

        st.subheader('최대 / 최소값 확인')
        st.selectbox('컬럼을 선택하시오')