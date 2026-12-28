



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
    def show_questions_answers():
        for i in range(len(questions)):
            st.write(f"**Q{i+1}:**{questions[i]}")
            st.write(f"Ans:**{answers[i]}")
            st.write("---")
    def main():
        apply_style()
        st.title("😊 bhai ki garments shop")
        
        st.write("neeche hamari shop ke sawal jawab diye gaye hain:")
        show_questions_answers()
        main()
        st.write("HELLO")
        
        
        
            

