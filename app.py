



import streamlit as st
st.set_page_config(page_title="bhai ki shop",page_icon="🛍️")
questions = ["q1", "q2", "q3", "q4", "q5"]
answers = ["a1", "a2", "a3", "a4","a5"]
def apply_style():
    st.markdown(""" <style>
    div.stButton>button:first-child{
    background-color:#7b66c1;
    color:white;
    border:none;
    padding:10px 25px;
    font-size:18px;}
    div.stButton>button:first-child:hover{background-color:#5f4aa8;
    color:white;}
    </style>
    """,unsafe_allow_html=True)
    def show_zip(questions_answers):
        for i, (question, answer) in enumerate(questions_answers.items()):
            st.subheader(f"{i+1}. {question}")
            st.write(answer)
    def main():
        apply_style()
        st.title("😊 bhai ki garments shop")
        
        st.write("neeche hamari shop ke sawal jawab diye gaye hain:")
        show_zip(dict(zip(questions,answers)))
        main()
        st.write("HELLO")
        
        
        
            

