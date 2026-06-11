import warnings
warnings.filterwarnings("ignore")

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate, load_prompt
import streamlit as st
import os

load_dotenv()

# Template auto-create karo agar exist nahi karta
if not os.path.exists('template.json'):
    template = PromptTemplate(
        template="""
Please summarize the research paper titled "{paper_input}" with the following specifications:
Explanation Style: {style_input}  
Explanation Length: {length_input}  
1. Mathematical Details:  
   - Include relevant mathematical equations if present in the paper.  
   - Explain the mathematical concepts using simple, intuitive code snippets where applicable.  
2. Analogies:  
   - Use relatable analogies to simplify complex ideas.  
If certain information is not available in the paper, respond with: "Insufficient information available" instead of guessing.  
Ensure the summary is clear, accurate, and aligned with the provided style and length.
""",
        input_variables=['paper_input', 'style_input', 'length_input']
    )
    template.save('template.json')
     
model = ChatGroq(
    model='llama-3.3-70b-versatile',
    temperature=0
)

st.header('Research Tool')

paper_input = st.selectbox("Select Research Paper Name", [
    "Attention Is All You Need",
    "BERT: Pre-training of Deep Bidirectional Transformers",
    "GPT-3: Language Models are Few-Shot Learners",
    "Diffusion Models Beat GANs on Image Synthesis"
])

style_input = st.selectbox("Select Explanation Style", [
    "Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"
])

length_input = st.selectbox("Select Explanation Length", [
    "Short (1-2 paragraphs)", "Medium (3-5 paragraphs)", "Long (detailed explanation)"
])

if st.button('Summarize'):
    with st.spinner('Thinking...'):
        try:
            template = load_prompt('template.json')
            chain = template | model
            result = chain.invoke({
                'paper_input': paper_input,
                'style_input': style_input,
                'length_input': length_input
            })
            st.write(result.content)
        except Exception as e:
            st.error(f"Error: {e}")


























































# import warnings
# warnings.filterwarnings("ignore")

# from dotenv import load_dotenv
# from langchain_groq import ChatGroq
# import streamlit as st

# load_dotenv()

# model = ChatGroq(
#     model='llama-3.3-70b-versatile',  # Free + fast model
#     temperature=0
# )

# st.header('Research Tool')
# user_input = st.text_input("Enter your query:")

# if st.button('Summarize'):
#     if user_input.strip():
#         with st.spinner('Thinking...'):
#             try:
#                 result = model.invoke(user_input)
#                 st.write(result.content)
#             except Exception as e:
#                 st.error(f"Error: {e}")
#     else:
#         st.warning("Please enter a query first!")