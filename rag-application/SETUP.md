# Setup Guide - RAG Application

## Required Environment Variables

Create a `.env` file in the project root directory with the following variables:

### 1. GOOGLE_API_KEY
**Required:** Yes  
**Description:** Your Google Gemini API key for AI model access (used for LLM generation)

**How to get it:**
1. Visit https://aistudio.google.com/app/apikey
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the generated key

**Example:**
```
GOOGLE_API_KEY=AIzaSyA_1QSB3tsJdDMJUgkX39FJNUSvvBFsrbg
```

### 2. OPENAI_API_KEY
**Required:** Yes  
**Description:** Your OpenAI API key for embedding model access (used for text embeddings)

**How to get it:**
1. Visit https://platform.openai.com/api-keys
2. Sign in with your OpenAI account
3. Click "Create new secret key"
4. Copy the generated key

**Example:**
```
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

### 3. POSTGRES_CONNECTION_STRING
**Required:** Yes  
**Description:** PostgreSQL database connection string with pgvector extension

**Format:**
```
postgresql+psycopg://username:password@host:port/database_name
```

**Example (Local PostgreSQL):**
```
POSTGRES_CONNECTION_STRING=postgresql+psycopg://postgres:mypassword@localhost:5432/rag_db
```

**Example (Cloud Services):**

**Supabase:**
```
POSTGRES_CONNECTION_STRING=postgresql+psycopg://postgres.xxxxx:password@aws-0-us-east-1.pooler.supabase.com:6543/postgres
```

**AWS RDS:**
```
POSTGRES_CONNECTION_STRING=postgresql+psycopg://admin:password@your-db-instance.xxxxx.us-east-1.rds.amazonaws.com:5432/ragdb
```

**Google Cloud SQL:**
```
POSTGRES_CONNECTION_STRING=postgresql+psycopg://user:password@/database?host=/cloudsql/project:region:instance
```

## PostgreSQL Setup

### Prerequisites
- PostgreSQL version >= 14
- pgvector extension enabled

### Enable pgvector Extension

Connect to your PostgreSQL database and run:

```sql
CREATE EXTENSION IF NOT EXISTS vector;
```

### Verify Extension

```sql
SELECT * FROM pg_extension WHERE extname = 'vector';
```

## Complete .env File Template

Create a `.env` file in the project root with this content:

```env
# Google Gemini API Key (for LLM generation)
GOOGLE_API_KEY=your_google_api_key_here

# OpenAI API Key (for embeddings)
OPENAI_API_KEY=your_openai_api_key_here

# PostgreSQL Connection String
POSTGRES_CONNECTION_STRING=postgresql+psycopg://user:password@host:port/database
```

## Installation Steps

1. **Clone the repository:**
   ```bash
   cd rag-application
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create .env file:**
   ```bash
   # Copy the template above and fill in your values
   # Or create manually:
   touch .env
   # Then edit with your credentials
   ```

5. **Set up PostgreSQL:**
   - Install PostgreSQL (if not already installed)
   - Create a database
   - Enable pgvector extension (see above)

6. **Run the application:**
   ```bash
   streamlit run app.py
   ```

## Troubleshooting

### Error: "GOOGLE_API_KEY not found"
- Make sure `.env` file exists in the project root
- Check that the variable name is exactly `GOOGLE_API_KEY`
- Verify the API key is valid

### Error: "OPENAI_API_KEY not found"
- Make sure `.env` file exists in the project root
- Check that the variable name is exactly `OPENAI_API_KEY`
- Verify the API key is valid

### Error: "POSTGRES_CONNECTION_STRING not found"
- Check that `.env` file exists
- Verify the connection string format is correct
- Test the connection string with a PostgreSQL client

### Error: "pgvector extension not found"
- Connect to your database and run: `CREATE EXTENSION IF NOT EXISTS vector;`
- Make sure you have superuser privileges or extension creation permissions

### Connection Issues
- Verify PostgreSQL is running
- Check firewall settings for cloud databases
- Ensure credentials are correct
- Test connection with `psql` command line tool

## Security Notes

⚠️ **Important:**
- Never commit `.env` file to version control
- `.env` is already in `.gitignore`
- Keep your API keys secure
- Use environment variables in production deployments

