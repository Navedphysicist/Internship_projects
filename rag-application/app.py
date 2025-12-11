import streamlit as st
import os
import tempfile
from dotenv import load_dotenv
from chains import (
    validate_file_type,
    validate_connection_string,
    process_and_index_document,
    get_context_from_query,
    generate_answer
)

load_dotenv()

# Configure page
st.set_page_config(
    page_title="RAG Application",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Check environment variables
google_api_key = os.getenv("GOOGLE_API_KEY")
openai_api_key = os.getenv("OPENAI_API_KEY")
connection_string = os.getenv("POSTGRES_CONNECTION_STRING")

if not google_api_key:
    st.error("GOOGLE_API_KEY not found. Please add your API key in .env file.")
    st.stop()

if not openai_api_key:
    st.error("OPENAI_API_KEY not found. Please add your API key in .env file.")
    st.stop()

is_valid, error_msg = validate_connection_string(connection_string)
if not is_valid:
    st.error(f"{error_msg}. Please add POSTGRES_CONNECTION_STRING in .env file.")
    st.stop()

# Initialize session state
if "processed_documents" not in st.session_state:
    st.session_state.processed_documents = {}
if "current_document_id" not in st.session_state:
    st.session_state.current_document_id = None
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Sidebar
with st.sidebar:
    st.header("Uploaded Documents")

    # File uploader
    uploaded_file = st.file_uploader(
        "Upload a file",
        type=["pdf", "txt"],
        key="file_uploader"
    )

    # Handle file upload
    if uploaded_file is not None:
        # Get collection name from filename
        collection_name = uploaded_file.name.rsplit(
            '.', 1)[0] if '.' in uploaded_file.name else uploaded_file.name

        # Check if document already processed
        if collection_name not in st.session_state.processed_documents:
            is_valid, error_msg = validate_file_type(uploaded_file.name)
            if not is_valid:
                st.error(error_msg)
            else:
                try:
                    with st.spinner("Processing document..."):
                        with tempfile.NamedTemporaryFile(delete=False, suffix=f".{uploaded_file.name.split('.')[-1]}") as tmp_file:
                            tmp_file.write(uploaded_file.getvalue())
                            tmp_file_path = tmp_file.name

                        vector_store, num_chunks, collection_name = process_and_index_document(
                            tmp_file_path,
                            uploaded_file.name,
                            connection_string,
                            openai_api_key
                        )

                        st.session_state.processed_documents[collection_name] = {
                            "file_name": uploaded_file.name,
                            "num_chunks": num_chunks,
                            "vector_store": vector_store
                        }
                        st.session_state.current_document_id = collection_name
                        st.session_state.chat_history = []

                        os.unlink(tmp_file_path)

                    st.success(f"✅ Document '{uploaded_file.name}' processed!")
                    st.rerun()

                except Exception as e:
                    st.error(f"Error: {str(e)}")
        else:
            # Document already processed, just set it as current
            if st.session_state.current_document_id != collection_name:
                st.session_state.current_document_id = collection_name
                st.session_state.chat_history = []
                st.rerun()

    # Document list
    if st.session_state.processed_documents:
        st.divider()
        st.subheader("Select Document")

        # Use radio buttons for document selection
        document_options = {doc_info['file_name']: name for name,
                            doc_info in st.session_state.processed_documents.items()}

        if document_options:
            selected_file = st.radio(
                "Choose a document:",
                options=list(document_options.keys()),
                key="document_selector"
            )

            if selected_file:
                selected_collection = document_options[selected_file]
                if st.session_state.current_document_id != selected_collection:
                    st.session_state.current_document_id = selected_collection
                    st.session_state.chat_history = []
                    st.rerun()

# Main area
st.title("RAG Chatbot")

if not st.session_state.processed_documents:
    st.info("Please upload a document from the sidebar to get started.")
else:
    if st.session_state.current_document_id:
        # Display current document
        current_doc_name = st.session_state.processed_documents[
            st.session_state.current_document_id]['file_name']
        st.caption(f"Chatting with: {current_doc_name}")

        # Display chat history
        for chat_item in st.session_state.chat_history:
            if chat_item['type'] == 'question':
                with st.chat_message("user"):
                    st.write(chat_item['content'])
            elif chat_item['type'] == 'answer':
                with st.chat_message("assistant"):
                    st.write(chat_item['content'])

        # Chat input
        if prompt := st.chat_input("Ask a question about the document..."):
            # Add user message to chat history
            st.session_state.chat_history.append({
                'type': 'question',
                'content': prompt
            })

            # Display user message
            with st.chat_message("user"):
                st.write(prompt)

            # Get answer
            try:
                with st.chat_message("assistant"):
                    with st.spinner("Thinking..."):
                        vector_store = st.session_state.processed_documents[
                            st.session_state.current_document_id]["vector_store"]

                        context = get_context_from_query(
                            vector_store, prompt, k=4)

                        if not context:
                            answer = "I don't have enough information in the document to answer this question."
                        else:
                            answer = generate_answer(
                                context, prompt, google_api_key)

                        st.write(answer)

                        # Add assistant message to chat history
                        st.session_state.chat_history.append({
                            'type': 'answer',
                            'content': answer
                        })
            except Exception as e:
                st.error(f"Error: {str(e)}")
    else:
        st.info("Please select a document from the sidebar to start chatting.")
