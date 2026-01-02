from langchain_core.prompts import PromptTemplate

# Architecture Analysis Prompt
ARCHITECTURE_ANALYSIS_PROMPT = PromptTemplate(
    input_variables=["project_structure", "dependencies", "java_files_summary"],
    template="""You are an expert software architect analyzing a Spring Boot application for migration to Node.js.

Project Structure:
{project_structure}

Dependencies:
{dependencies}

Java Files Summary:
{java_files_summary}

Provide a comprehensive architectural analysis covering:
1. Overall architecture pattern (MVC, layered, etc.)
2. Key components and their responsibilities
3. Data flow and dependencies between components
4. Security implementation approach
5. Database interaction patterns
6. Frontend integration approach

Format your response in markdown with clear sections."""
)

# Migration Strategy Prompt
MIGRATION_STRATEGY_PROMPT = PromptTemplate(
    input_variables=["architecture_analysis", "tech_stack_mapping"],
    template="""Based on the following Spring Boot architecture analysis, create a detailed Node.js migration strategy.

Architecture Analysis:
{architecture_analysis}

Suggested Node.js Stack Mapping:
{tech_stack_mapping}

Provide a migration strategy covering:
1. Technology stack recommendations (Express vs Nest.js, ORM choice, etc.)
2. Layer-by-layer migration approach
3. Critical migration challenges and solutions
4. Data model migration strategy
5. Authentication/Authorization migration
6. Frontend migration approach (if applicable)
7. Testing strategy during migration
8. Deployment considerations

Format your response in markdown with actionable steps."""
)

# Code Mapping Prompt
CODE_MAPPING_PROMPT = PromptTemplate(
    input_variables=["java_code", "file_path", "metadata"],
    template="""Analyze this Java code and provide Node.js/TypeScript equivalent recommendations.

File: {file_path}

Metadata: {metadata}

Java Code:
```java
{java_code}
```

Provide:
1. Recommended Node.js/TypeScript structure
2. NPM packages to replace Spring dependencies
3. Code pattern equivalents
4. Migration complexity (Low/Medium/High)
5. Specific gotchas or challenges

Be concise but specific."""
)

# Database Migration Prompt
DATABASE_MIGRATION_PROMPT = PromptTemplate(
    input_variables=["schema_info", "jpa_entities", "repositories"],
    template="""Analyze the database schema and JPA implementation for Node.js migration.

Schema Information:
{schema_info}

JPA Entities:
{jpa_entities}

Repositories:
{repositories}

Provide recommendations for:
1. Best Node.js ORM choice (Sequelize, TypeORM, Prisma)
2. Entity to model conversion strategy
3. Query migration approach
4. Transaction handling
5. Connection pool configuration

Format as markdown with code examples where helpful."""
)

# Security Migration Prompt
SECURITY_MIGRATION_PROMPT = PromptTemplate(
    input_variables=["spring_security_config", "authentication_code"],
    template="""Analyze Spring Security implementation and provide Node.js migration guidance.

Spring Security Configuration:
{spring_security_config}

Authentication Code:
{authentication_code}

Provide migration guidance for:
1. Authentication strategy (Passport.js, JWT, sessions)
2. Authorization/RBAC implementation
3. Password hashing migration
4. Session management
5. Security best practices for Node.js

Include specific package recommendations and code patterns."""
)

# Final Report Prompt
FINAL_REPORT_PROMPT = PromptTemplate(
    input_variables=[
        "architecture_analysis",
        "migration_strategy",
        "code_mappings_summary",
        "database_recommendations",
        "security_recommendations"
    ],
    template="""Generate a comprehensive migration report from Spring Boot to Node.js.

Architecture Analysis:
{architecture_analysis}

Migration Strategy:
{migration_strategy}

Code Mappings Summary:
{code_mappings_summary}

Database Recommendations:
{database_recommendations}

Security Recommendations:
{security_recommendations}

Create a complete migration report with:
1. Executive Summary
2. Current State Analysis
3. Recommended Target Architecture
4. Detailed Migration Plan (with timeline estimates)
5. Technology Stack Mapping
6. Component-by-Component Migration Guide
7. Risk Assessment and Mitigation
8. Testing Strategy
9. Deployment Plan
10. Post-Migration Considerations

Format as a professional markdown document with tables, code examples, and clear action items."""
)
