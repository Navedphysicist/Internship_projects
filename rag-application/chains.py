from langchain_community.document_loaders import PyMuPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import OpenAIEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_postgres import PGVector


# Validation methods
def validate_file_type(file_name):
    """Validate that file is PDF or text file"""
    if not file_name:
        return False, "No file provided"

    file_ext = file_name.lower().split('.')[-1]
    if file_ext not in ['pdf', 'txt']:
        return False, f"Unsupported file type: {file_ext}. Only PDF and TXT files are supported."

    return True, ""


def validate_connection_string(connection_string):
    """Validate PostgreSQL connection string exists"""
    if not connection_string:
        return False, "PostgreSQL connection string not found in environment variables"
    return True, ""


# Processing methods
def load_pdf(file_path):
    """Load PDF file using PyMuPDFLoader"""
    loader = PyMuPDFLoader(file_path)
    docs = loader.load()
    return docs


def load_text(file_path):
    """Load text file using TextLoader"""
    loader = TextLoader(file_path)
    docs = loader.load()
    return docs


def load_document(file_path, file_name):
    """Load document based on file type"""
    file_ext = file_name.lower().split('.')[-1]

    if file_ext == 'pdf':
        return load_pdf(file_path)
    elif file_ext == 'txt':
        return load_text(file_path)
    else:
        raise ValueError(f"Unsupported file type: {file_ext}")


def chunk_documents(docs):
    """Split documents into chunks using RecursiveCharacterTextSplitter"""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=10
    )

    # Combine all pages into single text
    full_text = ""
    for doc in docs:
        full_text += doc.page_content + "\n"

    # Split into chunks
    text_chunks = splitter.split_text(full_text)

    # Convert to Document objects
    chunks = [Document(page_content=chunk) for chunk in text_chunks]

    return chunks


def create_or_load_vector_store(collection_name, connection_string, api_key):
    """Create or load vector store for document"""
    # Initialize embeddings
    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small",
        api_key=api_key
    )

    # Create vector store using PGVector
    vector_store = PGVector(
        embeddings=embeddings,
        collection_name=collection_name,
        connection=connection_string
    )

    return vector_store


def process_and_index_document(file_path, file_name, connection_string, api_key):
    """Process document and add to vector store"""
    # Use filename as collection name (remove extension)
    collection_name = file_name.rsplit(
        '.', 1)[0] if '.' in file_name else file_name

    # Load document
    docs = load_document(file_path, file_name)

    if not docs or len(docs) == 0:
        raise ValueError("Document is empty or could not be loaded")

    # Chunk documents
    chunks = chunk_documents(docs)

    if not chunks or len(chunks) == 0:
        raise ValueError("Document could not be chunked")

    # Create or load vector store
    vector_store = create_or_load_vector_store(
        collection_name, connection_string, api_key)

    # Add documents to vector store (PGVector handles IDs automatically)
    vector_store.add_documents(chunks)

    return vector_store, len(chunks), collection_name


def get_context_from_query(vector_store, query, k=4):
    """Retrieve relevant chunks and combine into context string"""
    retriever = vector_store.as_retriever(search_kwargs={"k": k})
    retrieved_docs = retriever.invoke(query)

    # Combine retrieved documents into context string
    context_text = ""
    for doc in retrieved_docs:
        context_text += doc.page_content + "\n\n"

    return context_text.strip()


def generate_answer(context, question, api_key):
    """Generate answer using RAG chain"""
    # Initialize LLM
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=api_key
    )

    # Create prompt template
    prompt = ChatPromptTemplate.from_template("""
You are a helpful assistant that answers questions based on the provided context from a document.

Answer ONLY using the following context. If the context doesn't contain enough information to answer the question, say "I don't have enough information in the document to answer this question."

Context:
{context}

Question: {question}

Answer:
""")

    # Create chain
    chain = prompt | llm | StrOutputParser()

    # Invoke chain
    response = chain.invoke({
        "context": context,
        "question": question
    })

    return response
