def build_prompt(content_type, audience, tone, product, keywords):

    return f"""
You are an expert marketing and business content writer.

Create a detailed {content_type}.

Target Audience: {audience}

Tone: {tone}

Product/Service: {product}

Keywords: {keywords}

Instructions:
1. Create an attractive and professional title.
2. Write a detailed introduction.
3. Explain the problem faced by customers.
4. Explain how the product solves the problem.
5. Provide at least 5 key benefits.
6. Include real-world business applications.
7. Add a conclusion.
8. Include a strong call-to-action.
9. Use clear professional language.
10. Write at least 500 words.

Output:
"""