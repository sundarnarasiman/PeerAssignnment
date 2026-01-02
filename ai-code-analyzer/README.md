# Sakila Project Migration Analyzer

An AI-powered code analysis agent that analyzes the Spring Boot Sakila project and generates comprehensive Node.js migration recommendations using LangChain, Perplexity AI, and ChromaDB.

## Features

- 🔍 **Automated Code Analysis**: Scans and categorizes Java source files, configurations, and templates
- 🧠 **AI-Powered Insights**: Uses Perplexity AI (Llama 3.1) via LangChain for intelligent code analysis
- 📊 **Vector Database**: Stores code embeddings in ChromaDB for semantic search
- 📝 **Comprehensive Reports**: Generates detailed migration strategy documents
- 🗺️ **Technology Mapping**: Provides Spring Boot → Node.js equivalents
- 📦 **Dependency Analysis**: Analyzes Maven dependencies and suggests npm alternatives

## Prerequisites

- Python 3.8+
- Perplexity API Key (get $5 free credits)
- Access to the Sakila Spring Boot project

## Installation

1. Navigate to the analyzer directory:
```bash
cd ai-code-analyzer
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create `.env` file:
```bash
cp .env.example .env
```

4. Get your Perplexity API key:
   - Visit: https://www.perplexity.ai/settings/api
   - Sign up and generate an API key
   - Copy your key (starts with `pplx-...`)

5. Edit `.env` and add your Perplexity API key:
```env
PERPLEXITY_API_KEY=pplx-your_api_key_here
SOURCE_PROJECT_PATH=../
OUTPUT_REPORT_PATH=./reports
```

## Usage

Run the analyzer:

```bash
python src/main.py
```

The agent will:
1. Scan the Spring Boot project
2. Analyze code structure and dependencies
3. Build a vector database of code embeddings
4. Generate migration recommendations using Perplexity AI
5. Save a comprehensive report in `./reports/`

## Output

The analyzer generates a detailed markdown report including:

- **Architecture Analysis**: Current Spring Boot architecture breakdown
- **Migration Strategy**: Step-by-step Node.js migration plan
- **Technology Mapping**: Spring components → Node.js equivalents
- **Database Migration**: JPA to ORM conversion guide
- **Security Migration**: Spring Security → Passport.js/JWT
- **Risk Assessment**: Potential challenges and mitigation strategies
- **Timeline Estimates**: Realistic migration effort estimates

## Project Structure

```
ai-code-analyzer/
├── src/
│   ├── agents/
│   │   ├── code_analyzer.py      # Main analysis agent
│   │   └── report_generator.py   # Report generation agent
│   ├── prompts/
│   │   └── analysis_prompts.py   # LangChain prompts
│   ├── utils/
│   │   ├── code_parser.py        # Code parsing utilities
│   │   └── file_handler.py       # File operations
│   ├── vectorstore/
│   │   └── chroma_db.py          # ChromaDB management
│   ├── config.py                 # Configuration
│   └── main.py                   # Entry point
├── reports/                      # Generated reports
├── chroma_db/                    # Vector database (auto-created)
├── requirements.txt
├── .env.example
└── README.md
```

## Configuration Options

Edit `src/config.py` to customize:

- File extensions to analyze
- Directories to exclude
- Gemini model settings
- Vector database parameters

## Example Report Sections

### Architecture Analysis
- Component breakdown (Controllers, Services, Repositories, Entities)
- Dependency graph
- Design patterns used
- Security implementation

### Migration Strategy
- Recommended Node.js framework (Express/NestJS)
- ORM selection (TypeORM/Sequelize/Prisma)
- Step-by-step migration phases
- Testing approach

### Technology Mapping
```
Spring Boot → Express.js/Nest.js
Spring Data JPA → TypeORM/Sequelize
Thymeleaf → EJS/Handlebars/React
Spring Security → Passport.js + JWT
Maven → npm/yarn
JUnit → Jest/Mocha
```

## Advanced Usage

### Custom Analysis Queries

The ChromaDB vector store allows semantic search over the codebase:

```python
from vectorstore.chroma_db import ChromaDBManager

db = ChromaDBManager()
db.initialize_db()
results = db.similarity_search("authentication implementation", k=5)
```

### Regenerate Report

To regenerate the report with different parameters:

```python
from agents.report_generator import ReportGenerator
import json

with open('analysis_results.json', 'r') as f:
    analysis_results = json.load(f)

generator = ReportGenerator(analysis_results)
report = generator.generate_full_report()
generator.save_report(report, "custom_report.md")
```

## Troubleshooting

### API Key Issues
- Ensure your Google API key is valid and has Gemini API enabled
- Check API rate limits and quotas

### Memory Issues
- Large codebases may require more RAM
- Adjust `chunk_size` in ChromaDB configuration

### Path Issues
- Verify `SOURCE_PROJECT_PATH` points to correct directory
- Check file permissions

## Technology Stack

- **LangChain**: AI orchestration framework
- **Google Gemini 2.5**: Advanced language model for code analysis
- **ChromaDB**: Vector database for semantic code search
- **HuggingFace Transformers**: Text embeddings
- **Python 3.8+**: Core runtime

## License

This tool is provided as-is for the Sakila project migration.

## Support

For issues or questions:
1. Check the generated reports for detailed guidance
2. Review LangChain documentation
3. Consult Google Gemini API documentation
