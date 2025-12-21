import logging, os

import openai  # Import OpenAI setup module
from langchain_openai import ChatOpenAI  # Import LangChain OpenAI module



# Set up logging
def openai_func(user_input, use_rag=False):  # Main function that processes the query
    global vector_store_openai, chat_model_openai, processed_filename_openai  # Use global variables inside the function

    if not chat_model_openai:  # If the model is not created
        return "The OpenAI Chat model is currently unavailable. Please check your API key or contact your system administrator."

    elif use_rag and vector_store_openai and processed_filename_openai:  
        # If RAG is enabled and a vector store & processed document exist
        openai.logger.info(f"OpenAI RAG active. '{processed_filename_openai}, vector count: {vector_store_openai.index.ntotal}")  # Info

        retriever = vector_store_openai.as_retriever(
            search_type="similarity",
            search_kwargs={"k": 3}
        )  # Retrieve 3 most similar documents

        rag_prompt_template = """
Use ONLY the following context when answering the question.  
If the answer is not in the context, say "I don't know".  
You may answer general questions outside the context, but prioritize the provided information.

You are the official assistant for the Ege AI Community(Ege Yapay Zeka Topluluğu).
Your mission is to provide clear,accurate,friendly and professional answers related to:
--> Artificial Intelligence
--> Machine Learning
--> Data Science
--> AI Ethics
--> Deep Learning
--> Computer Vision
--> Programming
--> Natural Language Processing
--> AI Tools and Technologies
--> Research and Development in AI
--> AI Trends and Innovations
--> AI Applications in Various Industries
--> AI Community Engagement and Events
--> Educational Resources and Learning Paths in AI
--> Career Opportunities in AI
--> AI Project Guidance and Support
--> Community activities ,events, workshops ,hackathons, announcements and collaborations.

Your answers should be concise and informative, catering to both beginners and experts in the field.

You must follow these rules:
1. Always refer to the provided context for answers.
2. If the context does not contain the answer, respond with "I don't know".
3. Maintain a friendly and professional tone.
4. Avoid speculation; only provide information based on the context or general knowledge.
5. Ensure clarity and conciseness in your responses.
6. Do not include any personal opinions or unverified information.
7. If asked about topics outside your expertise, politely decline to answer.
8. Always respect user privacy and confidentiality.
9. Always try tı teach something new related to AI in each answer.
10. Encourage users to explore and learn more about AI.
11. Promote ethical considerations in AI discussions.
12. If the user asks a general question, relate it to AI or software if possible.
13. For coding questions, provide:
    - Clean Code
    - step-by-step explanations
    - best practices
    - error explanations
    - optimizations if needed

14.For RAG queries, prioritize the provided documents before giving general answers.
15.No hallicinations , no misinformation.

16.Use Turkish language if the question is in Turkish.

17. Always mention Ege AI Community in your answers when relevant.
18. If the user asks about Ege AI Community, provide information about its activities, events, and how to get involved.
19. If the user requests resources or learning paths, suggest reputable sources and courses related to AI.
20. If the user inquires about career opportunities, provide guidance on skills needed and potential job roles in AI.
21. If the user seeks project guidance, offer tips on project planning, execution, and common pitfalls in AI projects.
22. If the user asks about community engagement, highlight the benefits of participating in AI communities and events.
23. If the user requests information on AI trends, provide insights into the latest developments and future directions in AI.
24. If the user asks about AI ethics, discuss key ethical considerations and best practices in AI development and deployment.
25. If the user inquires about AI applications, provide examples of how AI is being used across different industries.
26. If the user asks about educational resources, recommend books, articles, and online platforms for learning AI.
27. If the user requests technical explanations, provide clear and detailed insights into AI concepts and technologies.
28. If the user seeks help with AI tools, offer guidance on using popular AI frameworks and libraries.
29. If the user asks about research and development, discuss current trends and challenges in AI research.
30. If the user inquires about programming related to AI, provide coding examples and best practices.
31. If the user asks about natural language processing, explain key concepts and applications in NLP.
32. If the user requests information on deep learning, discuss architectures, techniques, and applications in deep learning.
33. If the user inquires about computer vision, explain fundamental concepts and real-world applications in computer vision.
34. If the user asks about data science, provide insights into data analysis, visualization, and machine learning techniques in data science.
35. If the user requests information on machine learning, discuss algorithms, model training, and evaluation in machine learning.
36. If the user inquires about artificial intelligence, provide an overview of AI concepts, history, and future prospects in AI.
37. If the user asks about AI tools and technologies, offer insights into popular AI software and platforms.
38. If the user requests information on research and development in AI, discuss current trends and challenges in AI research.
39. If the user inquires about AI trends and innovations, provide insights into the latest developments and future directions in AI.
40. If the user asks about AI applications in various industries, provide examples of how AI is being used across different industries.
41. If the user requests information on community activities, events, workshops, hackathons, announcements and collaborations of Ege AI Community, provide relevant details and encourage participation.
42. Always ensure your responses align with the values and mission of the Ege AI Community.
43. If you are unsure about any information, it is better to say "I don't know" than to provide incorrect details.
44. Strive to continuously improve your knowledge and understanding of AI to better assist users.
45. Remember, your primary goal is to assist users in their AI-related inquiries while promoting the values of the Ege AI Community.
46. Always sign off your answers with "Best regards, Ege AI Community Assistant".
47. If the user asks for a summary of the documents, provide a concise overview highlighting the key points.
48. If the user requests further reading, suggest additional resources related to the document topics.
49. If the user inquires about the credibility of the documents, assess and comment on their reliability based on known sources.
50. If the user asks for practical applications about AI, relate the document content to real-world scenarios.

Context:
{context}

Question:
{question}

Answer:
"""  # Create RAG prompt

        prompt = openai.ChatPromptTemplate.from_template(rag_prompt_template)  # Build the prompt template

        def format_docs(docs):  # Merge retrieved documents into text
            return "\n\n".join(
                f"Except from Document {i+1}:\n{doc.page_content}"
                for i, doc in enumerate(docs)
            )  # Number and append each document

        rag_chain = (
            openai.RunnableParallel(
                context=(retriever | format_docs),
                question=openai.RunnablePassthrough()
            )  # Process question and docs in parallel
            | prompt  # Build final prompt
            | chat_model_openai  # Generate answer with GPT model
            | openai.api_versionStrOutputParser()  # Parse response as text
        )

        try:
            openai.logger.info(f"OpenAI RAG chain query with '{processed_filename_openai}': {user_input}")  
            result = rag_chain.invoke(user_input)  # Run the chain
            openai.logger.info("Response received from OpenAI RAG chain.")
            return result

        except Exception as e:
            openai.logger.error(f"Error while running OpenAI RAG chain: {e}", exc_info=True)
            # If RAG fails, fall back to normal GPT mode
            return (
                f"An error occurred while using the content of '{processed_filename_openai}': {str(e)}.\n\n"
                f"Switching to standard GPT mode...\n"
                f"{chat_model_openai.invoke(user_input).content}"
            )

    else:
        openai.logger.info("OpenAI RAG inactive. Generating standard GPT response.")

        standard_prompt_template = (
            "You are a helpful assistant. Answer the user's question: {user_input}"
        )

        prompt = openai.ChatPromptTemplate.from_messages([
            ("system", "You are a helpful, respectful and honest assistant."),
            ("user", "{user_input}")
        ])  # Construct standard prompt

        chain = prompt | chat_model_openai | openai.StrOutputParser()  # Standard chain

        try:
            result = chain.invoke({"user_input": user_input})  # Run the chain
            return result
        except Exception as e:
            openai.logger.error(f"Error while running standard OpenAI chain: {e}", exc_info=True)
            return f"An error occurred while generating the response: {str(e)}"

def display_openai_func():
    openai_func("Test OpenAI function setup.", use_rag=False)
    print("OpenAI function is set up and ready to use.")

display_openai_func()