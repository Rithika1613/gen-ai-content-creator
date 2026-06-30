import streamlit as st

from prompts import build_prompt
from content_generator import generate_content

# Page Configuration
st.set_page_config(
    page_title="Generative AI Content Creator",
    page_icon="✍️",
    layout="wide"
)

# Title
st.title("✍️ Industry-Oriented Generative AI Content Creation System")

st.write(
    "Generate high-quality marketing and business content using Prompt Engineering and Generative AI."
)

# Content Type
content_type = st.selectbox(
    "Content Type",
    [
        "Blog Post",
        "Product Description",
        "Social Media Caption",
        "Advertisement Copy",
        "Email Campaign",
        "Business Proposal"
    ]
)

# Audience
audience = st.text_input(
    "Target Audience",
    placeholder="Example: Small Business Owners"
)

# Tone
tone = st.selectbox(
    "Tone",
    [
        "Professional",
        "Friendly",
        "Persuasive",
        "Formal",
        "Casual",
        "Motivational"
    ]
)

# Product / Service
product = st.text_area(
    "Product / Service",
    placeholder="Example: AI-Powered Accounting Software"
)

# Keywords
keywords = st.text_input(
    "Keywords",
    placeholder="Example: AI accounting, automated bookkeeping"
)

# Generate Button
if st.button("Generate Content"):

    if not audience or not product or not keywords:
        st.warning("Please fill all fields.")

    else:

        try:

            with st.spinner("Generating Content..."):

                prompt = build_prompt(
                    content_type,
                    audience,
                    tone,
                    product,
                    keywords
                )

                content = generate_content(prompt)

            st.success("Content Generated Successfully!")

            st.subheader("Generated Content")

            st.write(content)

            # Save content to file
            with open(
                "generated_content.txt",
                "w",
                encoding="utf-8"
            ) as file:
                file.write(content)

            st.success(
                "Content saved to generated_content.txt"
            )

        except Exception as e:

            st.error(f"Error: {str(e)}")