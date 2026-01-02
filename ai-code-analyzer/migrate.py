#!/usr/bin/env python3
"""
Auto-Migration Script
Identifies and migrates low-complexity Java components to TypeScript/Node.js
"""

import sys
import os
from pathlib import Path

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from utils.complexity_analyzer import ComplexityAnalyzer
from agents.migration_agent import MigrationAgent
from utils.typescript_generator import TypeScriptGenerator
from config import Config


def print_banner():
    """Print application banner"""
    print("\n" + "="*60)
    print("🤖  JAVA TO TYPESCRIPT AUTO-MIGRATION AGENT  🤖")
    print("="*60)
    print("Powered by Ollama (Qwen2.5-Coder) & LangChain")
    print("="*60 + "\n")


def main():
    """Main migration workflow"""
    print_banner()
    
    # Initialize configuration
    config = Config()
    
    # Get project path from config
    project_path = config.SOURCE_PROJECT_PATH
    print(f"📂 Analyzing project: {project_path}\n")
    
    # Step 1: Analyze complexity
    print("="*60)
    print("STEP 1: COMPLEXITY ANALYSIS")
    print("="*60 + "\n")
    
    analyzer = ComplexityAnalyzer()
    low_complexity_components = analyzer.find_low_complexity_components(project_path)
    
    if not low_complexity_components:
        print("❌ No low-complexity components found for migration.")
        return
    
    print(f"✅ Found {len(low_complexity_components)} low-complexity components\n")
    
    # Display findings
    print("📊 Low-Complexity Components:")
    print("-" * 60)
    for idx, component in enumerate(low_complexity_components, 1):
        print(f"{idx}. {component['file_name']}")
        print(f"   Type: {component['component_type']}")
        print(f"   Complexity Score: {component['complexity_score']}")
        print(f"   Lines of Code: {component['lines_of_code']}")
        print(f"   Methods: {component['method_count']}")
        print()
    
    # Ask user for confirmation
    print("\n" + "="*60)
    response = input(f"Migrate these {len(low_complexity_components)} components? (y/n): ")
    if response.lower() != 'y':
        print("❌ Migration cancelled.")
        return
    
    # Step 2: Initialize migration agent
    print("\n" + "="*60)
    print("STEP 2: INITIALIZING MIGRATION AGENT")
    print("="*60 + "\n")
    
    migration_agent = MigrationAgent()
    print("✅ Migration agent initialized\n")
    
    # Step 3: Initialize TypeScript generator
    print("="*60)
    print("STEP 3: SETTING UP OUTPUT STRUCTURE")
    print("="*60 + "\n")
    
    ts_generator = TypeScriptGenerator(output_base_path="./migrated_code")
    print()
    
    # Step 4: Migrate components
    print("="*60)
    print("STEP 4: MIGRATING COMPONENTS")
    print("="*60 + "\n")
    
    migrated_files = []
    controllers = []
    services = []
    repositories = []
    
    for idx, component in enumerate(low_complexity_components, 1):
        print(f"[{idx}/{len(low_complexity_components)}] Migrating {component['file_name']}...")
        
        try:
            # Migrate based on component type
            if component['component_type'] == 'controller':
                result = migration_agent.migrate_controller(
                    component['raw_content'],
                    component['file_name']
                )
                controllers.append(result['target_file'])
            elif component['component_type'] == 'service':
                result = migration_agent.migrate_service(
                    component['raw_content'],
                    component['file_name']
                )
                services.append(result['target_file'])
            elif component['component_type'] == 'repository':
                result = migration_agent.migrate_repository(
                    component['raw_content'],
                    component['file_name']
                )
                repositories.append(result['target_file'])
            else:
                print(f"   ⚠️  Skipping unknown component type: {component['component_type']}")
                continue
            
            # Save migrated file
            file_path = ts_generator.save_migrated_file(result)
            migrated_files.append(component['file_name'])
            
            print(f"   ✅ Successfully migrated\n")
            
        except Exception as e:
            print(f"   ❌ Error: {str(e)}\n")
            continue
    
    # Step 5: Generate project files
    print("="*60)
    print("STEP 5: GENERATING PROJECT FILES")
    print("="*60 + "\n")
    
    ts_generator.generate_package_json()
    ts_generator.generate_tsconfig()
    ts_generator.generate_main_ts()
    ts_generator.generate_app_module(controllers, services)
    
    # Generate README
    migration_summary = {
        'controllers_count': len(controllers),
        'services_count': len(services),
        'repositories_count': len(repositories),
        'migrated_files': migrated_files
    }
    ts_generator.generate_readme(migration_summary)
    
    # Step 6: Summary
    print("\n" + "="*60)
    print("✅ MIGRATION COMPLETE!")
    print("="*60 + "\n")
    
    print("📊 Migration Summary:")
    print(f"   • Controllers: {len(controllers)}")
    print(f"   • Services: {len(services)}")
    print(f"   • Repositories: {len(repositories)}")
    print(f"   • Total Files: {len(migrated_files)}")
    print()
    
    migration_path = ts_generator.get_migration_path()
    print(f"📁 Migrated code location: {migration_path}")
    print()
    
    print("🚀 Next Steps:")
    print("   1. Review the migrated code")
    print(f"   2. cd {migration_path}")
    print("   3. npm install")
    print("   4. Configure .env file")
    print("   5. npm run start:dev")
    print()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Migration cancelled by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Fatal error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
