PROBLEM STATEMENT (1)task - 4 
(https://github.com/srihitha004/k8s-security-scanner)
The hardest part of this project was handling different Kubernetes YAML structures and implementing security checks accurately. Different Kubernetes resources store pod specifications at different levels, so I had to build a common workload extraction mechanism to analyze them consistently. Another challenge was handling security context inheritance between pods and containers, especially when container-level settings override pod-level settings. I addressed this by normalizing the workload structure and applying reusable security rules. This helped make the scanner more reliable and maintainable.

problem statement(1)task -5 
(https://github.com/srihitha004/onlinetimetablegenerator_project/blob/main/ttms.sql)
The hardest part of this project was designing and managing the database structure for timetable information. I had to organize data for different semesters, subjects, teachers and classrooms while maintaining consistency between them. The challenging part was managing teacher and classroom availability and ensuring that the same teacher or classroom was not assigned to multiple classes during the same time slot. I worked on structuring the tables, defining primary keys and managing the relationships between the different records to support timetable management efficiently.


PROBLEM STATEMENT -2
TASK 1)self-Rating (LLM, Deep Learning, AI, ML)
Technology	Self-Rating
-Large Language Models (LLM) -	B
-Deep Learning -	B
-Artificial Intelligence (AI) -	B
-Machine Learning (ML)	- B
Introduction to Machine Learning on AWS (AWS-ML-1), offered by AWS through edX, issued June 15, 2024. Certificate ID: a273e9a3d24f419c58daa660cbffe1
Introduction to Generative AI (AI0121EN), offered by IBM through edX, issued June 19, 2024. Certificate ID: a08a49e93f2e4e9680fc7eb1143c2969
Python Basics for Data Science (PY0101EN), offered by IBM through edX, issued June 20, 2024. Certificate ID: 3745cb88a4e04828b0e95ce8f3517686
Foundations of Cybersecurity, Google via Coursera, issued January 5, 2024. Verify: https://coursera.org/verify/RQ2WCDYSM29N
Artificial Intelligence (AI) short-term internship, SkillDzire with APSCHE (approved by AICTE), 2 months, issued July 1, 2024. Certificate ID: SDST-03966

TASK 2). Key Architectural Components of an LLM-Based Chatbot

To build an LLM-based chatbot, we need a few components that work together to understand user questions and provide meaningful responses.
**Key Architectural Components:**
- **User Interface:** This is where users interact with the chatbot by typing their questions and viewing the responses. We can develop this using React.js or Angular.
- **Backend:** The backend acts as a connection between the frontend and the AI model. It receives user queries, processes them and sends them to the LLM through an API.
- **Large Language Model (LLM):** This is the main component responsible for understanding the user's question and generating a response. Models such as GPT, Gemini or Llama can be used.
- **Prompt and Context Management:** The chatbot needs proper instructions and relevant conversation history to understand what the user is asking. This helps maintain the flow of conversation and generate more relevant answers.
- **Database and Memory:** A database can store user details and conversation history when required. This allows the chatbot to maintain context across interactions.
- **Knowledge Retrieval (RAG):** If the chatbot needs to answer questions using specific documents or company information, we can use Retrieval-Augmented Generation (RAG). It retrieves relevant information from a knowledge source and provides it to the LLM before generating the answer.
- **Security and Monitoring:** The application should validate user inputs, protect sensitive information, handle errors and monitor the quality of responses.
**High-Level Approach:**
First, the user enters a question through the chatbot interface. The backend receives the question and prepares it along with the required instructions and conversation history. If external information is needed, the system retrieves relevant data using RAG. This information is then passed to the LLM, which processes the input and generates a response. Finally, the backend sends the response back to the frontend, where it is displayed to the user.
The main goal is to connect these components properly so that the chatbot can understand questions, maintain context and provide useful responses.

TASK 3) Vector Databases and Their Selection for a Hypothetical Problem
A vector database is used to store and retrieve information in the form of numerical representations called vectors. These vectors are generated using embedding models, which convert text, images or other data into numbers.
The main purpose of a vector database is to find information that is similar in meaning to a given search query. Unlike traditional databases, it does not depend only on exact keyword matching.
**Hypothetical Problem: AI Chatbot for College Students**
I would like to develop a chatbot that helps students get answers to questions related to college activities, academic rules, examinations, attendance and placements. The chatbot should understand students' questions and provide answers using information from college documents.
**Vector Database Selection: Pinecone**
For this application, I would select Pinecone as the vector database for the following reasons:
- **Semantic Search:** Finds information based on the meaning of a question, even when different words are used.
- **Metadata Filtering:** Allows information to be filtered based on details such as document type, department or academic year.
- **Scalability:** Supports adding more college documents as the application grows.
- **Cloud-Based Management:** Reduces the effort required to maintain database infrastructure.
- **RAG Compatibility:** Integrates with Retrieval-Augmented Generation to provide relevant information to an LLM before generating an answer.
**Implementation Approach:**
- Collect college documents such as academic policies, examination guidelines and placement details.
- Extract the content and divide it into smaller sections.
- Generate embeddings for each section using an embedding model.
- Store the embeddings and related document information in Pinecone.
- Convert the student's question into an embedding when a query is received.
- Retrieve relevant information from Pinecone using similarity search.
- Pass the retrieved information to the LLM along with the student's question.
- Generate a response using the retrieved content and display it to the student.
**Conclusion:**
I would choose Pinecone because it makes it easier to retrieve relevant information from a large collection of documents. Combining it with an LLM and RAG would help create a college chatbot that provides useful and context-based answers to students.

Problem Statement – Assignment 3

Project Link:
https://github.com/srihitha004/onlinetimetablegenerator_project
Why is this project challenging?
The challenging part was managing timetable allocations for different subjects, teachers, classrooms and semesters while maintaining proper scheduling.
Ensuring that the same teacher or classroom was not assigned to multiple classes during the same time slot required careful handling of timetable logic.
Designing the database relationships and implementing the timetable generation process while keeping the data consistent was another major challenge.
