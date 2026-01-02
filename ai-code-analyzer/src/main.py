#!/usr/bin/env python3
"""
Sakila Project Migration Analyzer
Main entry point for the AI agent that analyzes Spring Boot code
and generates Node.js migration recommendations.
"""

import sys
import os
from datetime import datetime
from agents.code_analyzer import CodeAnalyzer
from agents.report_generator import ReportGenerator
from config import Config

def print_banner():
    """Print welcome banner"""
    banner = """
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║      🤖 Sakila Project Migration Analyzer 🤖              ║
║                                                           ║
║      Spring Boot → Node.js Migration Assistant           ║
║      Powered by Ollama (Qwen2.5-Coder) & LangChain      ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
"""
    print(banner)

def validate_config():
    """Validate configuration"""
    config = Config()
    
    # Check if Ollama is running
    import requests
    try:
        response = requests.get(f"{config.OLLAMA_BASE_URL}/api/tags", timeout=5)
        if response.status_code != 200:
            print("❌ ERROR: Cannot connect to Ollama")
            print("Please start Ollama: ollama serve")
            sys.exit(1)
    except Exception as e:
        print("❌ ERROR: Ollama is not running")
        print("Please start Ollama: ollama serve")
        print("Or install it: curl -fsSL https://ollama.com/install.sh | sh")
        sys.exit(1)
    
    if not os.path.exists(config.SOURCE_PROJECT_PATH):
        print(f"❌ ERROR: Source project path not found: {config.SOURCE_PROJECT_PATH}")
        sys.exit(1)
    
    print("✅ Configuration validated")

def main():
    """Main execution flow"""
    print_banner()
    
    print("🔧 Validating configuration...")
    validate_config()
    
    try:
        # Step 1: Analyze the codebase
        print("\n" + "="*60)
        print("PHASE 1: CODE ANALYSIS")
        print("="*60 + "\n")
        
        analyzer = CodeAnalyzer()
        analysis_results = analyzer.analyze_project()
        
        # Print summary
        print("\n" + analyzer.get_analysis_summary())
        
        # Step 2: Generate migration report
        print("\n" + "="*60)
        print("PHASE 2: REPORT GENERATION")
        print("="*60 + "\n")
        
        report_generator = ReportGenerator(analysis_results)
        final_report = report_generator.generate_full_report()
        
        # Step 3: Save report
        print("\n" + "="*60)
        print("PHASE 3: SAVING REPORT")
        print("="*60 + "\n")
        
        report_path = report_generator.save_report(final_report)
        
        # Final summary
        print("\n" + "="*60)
        print("✅ ANALYSIS COMPLETE!")
        print("="*60)
        print(f"\n📊 Report generated: {report_path}")
        print("\n💡 Next Steps:")
        print("   1. Review the migration report")
        print("   2. Plan your migration sprints")
        print("   3. Start with low-complexity components")
        print("   4. Set up Node.js project structure")
        print("   5. Begin incremental migration")
        
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
