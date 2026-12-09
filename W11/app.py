import streamlit as st

st.metric(
    label="學生人數",
    value=12,
    delta=-2,
    help="與上週相比，學生人數減少了2人",
    border=True,
)
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("學生人數", 12)
with col2:
    st.metric("平均分數", 78.5)
with col3:
    st.metric("最高分", 95)
class_choice = st.sidebar.selectbox("選擇班級", ["全部", "101", "102"])
