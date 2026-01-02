"""
TypeScript Code Generator
Handles output directory structure and file generation
"""

import os
import json
from pathlib import Path
from datetime import datetime
from typing import List, Dict


class TypeScriptGenerator:
    """Manages TypeScript code generation and file output"""
    
    def __init__(self, output_base_path: str = "./migrated_code"):
        self.output_base_path = output_base_path
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.migration_path = os.path.join(output_base_path, f"migration_{self.timestamp}")
        self._setup_directory_structure()
    
    def _setup_directory_structure(self):
        """Create NestJS-style directory structure"""
        directories = [
            self.migration_path,
            os.path.join(self.migration_path, "src"),
            os.path.join(self.migration_path, "src", "controllers"),
            os.path.join(self.migration_path, "src", "services"),
            os.path.join(self.migration_path, "src", "repositories"),
            os.path.join(self.migration_path, "src", "entities"),
            os.path.join(self.migration_path, "src", "dto"),
            os.path.join(self.migration_path, "src", "common"),
        ]
        
        for directory in directories:
            os.makedirs(directory, exist_ok=True)
        
        print(f"✅ Created migration directory: {self.migration_path}")
    
    def save_migrated_file(self, migration_result: Dict) -> str:
        """Save migrated TypeScript code to appropriate directory"""
        component_type = migration_result['component_type']
        target_file = migration_result['target_file']
        typescript_code = migration_result['typescript_code']
        
        # Determine target directory
        if component_type == 'controller':
            target_dir = os.path.join(self.migration_path, "src", "controllers")
        elif component_type == 'service':
            target_dir = os.path.join(self.migration_path, "src", "services")
        elif component_type == 'repository':
            target_dir = os.path.join(self.migration_path, "src", "repositories")
        else:
            target_dir = os.path.join(self.migration_path, "src", "common")
        
        # Full file path
        file_path = os.path.join(target_dir, target_file)
        
        # Write the file
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(typescript_code)
        
        print(f"✅ Saved: {file_path}")
        return file_path
    
    def generate_package_json(self, project_name: str = "sakila-nodejs"):
        """Generate package.json for the Node.js project"""
        package_json = {
            "name": project_name,
            "version": "1.0.0",
            "description": "Migrated from Spring Boot to Node.js/TypeScript",
            "main": "dist/main.js",
            "scripts": {
                "build": "nest build",
                "start": "nest start",
                "start:dev": "nest start --watch",
                "start:prod": "node dist/main",
                "lint": "eslint \"{src,apps,libs,test}/**/*.ts\" --fix",
                "test": "jest"
            },
            "dependencies": {
                "@nestjs/common": "^10.0.0",
                "@nestjs/core": "^10.0.0",
                "@nestjs/platform-express": "^10.0.0",
                "@nestjs/typeorm": "^10.0.0",
                "typeorm": "^0.3.17",
                "mysql2": "^3.6.0",
                "class-validator": "^0.14.0",
                "class-transformer": "^0.5.1",
                "reflect-metadata": "^0.1.13",
                "rxjs": "^7.8.1"
            },
            "devDependencies": {
                "@nestjs/cli": "^10.0.0",
                "@nestjs/schematics": "^10.0.0",
                "@nestjs/testing": "^10.0.0",
                "@types/express": "^4.17.17",
                "@types/node": "^20.3.1",
                "@typescript-eslint/eslint-plugin": "^6.0.0",
                "@typescript-eslint/parser": "^6.0.0",
                "eslint": "^8.42.0",
                "jest": "^29.5.0",
                "prettier": "^3.0.0",
                "ts-jest": "^29.1.0",
                "ts-node": "^10.9.1",
                "typescript": "^5.1.3"
            }
        }
        
        file_path = os.path.join(self.migration_path, "package.json")
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(package_json, f, indent=2)
        
        print(f"✅ Generated: {file_path}")
    
    def generate_tsconfig(self):
        """Generate tsconfig.json for TypeScript configuration"""
        tsconfig = {
            "compilerOptions": {
                "module": "commonjs",
                "declaration": True,
                "removeComments": True,
                "emitDecoratorMetadata": True,
                "experimentalDecorators": True,
                "allowSyntheticDefaultImports": True,
                "target": "ES2021",
                "sourceMap": True,
                "outDir": "./dist",
                "baseUrl": "./",
                "incremental": True,
                "skipLibCheck": True,
                "strictNullChecks": False,
                "noImplicitAny": False,
                "strictBindCallApply": False,
                "forceConsistentCasingInFileNames": False,
                "noFallthroughCasesInSwitch": False,
                "paths": {
                    "@/*": ["src/*"]
                }
            },
            "include": ["src/**/*"],
            "exclude": ["node_modules", "dist"]
        }
        
        file_path = os.path.join(self.migration_path, "tsconfig.json")
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(tsconfig, f, indent=2)
        
        print(f"✅ Generated: {file_path}")
    
    def generate_main_ts(self):
        """Generate main.ts entry point"""
        main_content = """import { NestFactory } from '@nestjs/core';
import { AppModule } from './app.module';
import { ValidationPipe } from '@nestjs/common';

async function bootstrap() {
  const app = await NestFactory.create(AppModule);
  
  // Enable validation
  app.useGlobalPipes(new ValidationPipe({
    whitelist: true,
    forbidNonWhitelisted: true,
    transform: true,
  }));
  
  // Enable CORS
  app.enableCors();
  
  const port = process.env.PORT || 3000;
  await app.listen(port);
  console.log(`🚀 Application is running on: http://localhost:${port}`);
}
bootstrap();
"""
        
        file_path = os.path.join(self.migration_path, "src", "main.ts")
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(main_content)
        
        print(f"✅ Generated: {file_path}")
    
    def generate_app_module(self, controllers: List[str], services: List[str]):
        """Generate app.module.ts with all controllers and services"""
        
        # Generate imports
        controller_imports = []
        service_imports = []
        
        for controller in controllers:
            class_name = self._filename_to_classname(controller, 'Controller')
            import_path = f"./controllers/{controller.replace('.controller.ts', '.controller')}"
            controller_imports.append(f"import {{ {class_name} }} from '{import_path}';")
        
        for service in services:
            class_name = self._filename_to_classname(service, 'Service')
            import_path = f"./services/{service.replace('.service.ts', '.service')}"
            service_imports.append(f"import {{ {class_name} }} from '{import_path}';")
        
        imports_section = '\n'.join(controller_imports + service_imports)
        
        # Generate module content
        app_module_content = f"""import {{ Module }} from '@nestjs/common';
import {{ TypeOrmModule }} from '@nestjs/typeorm';
{imports_section}

@Module({{
  imports: [
    TypeOrmModule.forRoot({{
      type: 'mysql',
      host: process.env.DB_HOST || 'localhost',
      port: parseInt(process.env.DB_PORT) || 3306,
      username: process.env.DB_USERNAME || 'root',
      password: process.env.DB_PASSWORD || '',
      database: process.env.DB_DATABASE || 'sakila',
      entities: [__dirname + '/**/*.entity{{.ts,.js}}'],
      synchronize: false, // Set to true only in development
    }}),
  ],
  controllers: [{', '.join([self._filename_to_classname(c, 'Controller') for c in controllers])}],
  providers: [{', '.join([self._filename_to_classname(s, 'Service') for s in services])}],
}})
export class AppModule {{}}
"""
        
        file_path = os.path.join(self.migration_path, "src", "app.module.ts")
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(app_module_content)
        
        print(f"✅ Generated: {file_path}")
    
    def generate_readme(self, migration_summary: Dict):
        """Generate README.md with migration information"""
        readme_content = f"""# Sakila Node.js Migration

## Migration Summary

**Generated:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

### Migrated Components

- **Controllers:** {migration_summary.get('controllers_count', 0)}
- **Services:** {migration_summary.get('services_count', 0)}
- **Repositories:** {migration_summary.get('repositories_count', 0)}

### Technology Stack

- **Framework:** NestJS
- **Language:** TypeScript
- **ORM:** TypeORM
- **Database:** MySQL (Sakila)

## Setup Instructions

### 1. Install Dependencies

```bash
npm install
```

### 2. Configure Database

Create a `.env` file:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USERNAME=root
DB_PASSWORD=your_password
DB_DATABASE=sakila
PORT=3000
```

### 3. Run the Application

Development mode:
```bash
npm run start:dev
```

Production mode:
```bash
npm run build
npm run start:prod
```

## Project Structure

```
src/
├── controllers/     # HTTP request handlers
├── services/        # Business logic
├── repositories/    # Data access layer
├── entities/        # Database entities
├── dto/            # Data Transfer Objects
├── common/         # Shared utilities
├── app.module.ts   # Main application module
└── main.ts         # Application entry point
```

## Next Steps

1. Review migrated code for accuracy
2. Add missing business logic
3. Implement error handling
4. Add unit tests
5. Configure CI/CD pipeline
6. Deploy to production

## Migration Notes

This code was automatically migrated from Spring Boot using AI-powered tools.
Please review carefully before deploying to production.

### Low Complexity Components Migrated

These components were selected based on low complexity scores:
{self._format_migration_list(migration_summary.get('migrated_files', []))}
"""
        
        file_path = os.path.join(self.migration_path, "README.md")
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(readme_content)
        
        print(f"✅ Generated: {file_path}")
    
    def _filename_to_classname(self, filename: str, suffix: str) -> str:
        """Convert kebab-case filename to PascalCase class name"""
        # Remove .ts extension and component type
        name = filename.replace('.controller.ts', '').replace('.service.ts', '').replace('.repository.ts', '')
        
        # Convert kebab-case to PascalCase
        parts = name.split('-')
        class_name = ''.join(word.capitalize() for word in parts)
        
        return f"{class_name}{suffix}"
    
    def _format_migration_list(self, files: List[str]) -> str:
        """Format list of migrated files for README"""
        if not files:
            return "- None"
        
        return '\n'.join([f"- {f}" for f in files])
    
    def get_migration_path(self) -> str:
        """Return the path to the migration directory"""
        return self.migration_path
