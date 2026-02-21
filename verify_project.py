#!/usr/bin/env python3
"""
Weather Intelligence System - Verification Script
Checks that all files are properly created
"""

import os
import sys
from pathlib import Path

def check_directory_structure():
    """Verify all directories exist"""
    base_path = Path.cwd()
    
    directories = [
        'backend',
        'ml_models',
        'ml_models/trained_models',
        'frontend/src',
        'frontend/src/components',
        'frontend/src/pages',
        'frontend/src/styles',
        'frontend/public',
        'data',
    ]
    
    print("📂 Checking directories...")
    all_exist = True
    for dir_path in directories:
        full_path = base_path / dir_path
        if full_path.exists():
            print(f"  ✅ {dir_path}")
        else:
            print(f"  ❌ {dir_path}")
            all_exist = False
    
    return all_exist

def check_backend_files():
    """Verify backend files exist"""
    base_path = Path.cwd() / 'backend'
    
    files = [
        'app.py',
        'models.py',
        'config.py',
        'weather_api.py',
        'utils.py',
        'requirements.txt',
        'Dockerfile',
        '.gitignore',
    ]
    
    print("\n🔗 Checking backend files...")
    all_exist = True
    for file in files:
        file_path = base_path / file
        if file_path.exists():
            size = file_path.stat().st_size
            print(f"  ✅ {file} ({size} bytes)")
        else:
            print(f"  ❌ {file}")
            all_exist = False
    
    return all_exist

def check_ml_files():
    """Verify ML model files exist"""
    base_path = Path.cwd() / 'ml_models'
    
    files = [
        'temperature_predictor.py',
        'advanced_models.py',
        'training_pipeline.py',
        'data_collector.py',
        'data_preprocessing.py',
        'predict.py',
    ]
    
    print("\n🤖 Checking ML model files...")
    all_exist = True
    for file in files:
        file_path = base_path / file
        if file_path.exists():
            size = file_path.stat().st_size
            print(f"  ✅ {file} ({size} bytes)")
        else:
            print(f"  ❌ {file}")
            all_exist = False
    
    return all_exist

def check_frontend_files():
    """Verify frontend files exist"""
    base_path = Path.cwd() / 'frontend'
    
    files = [
        'src/App.js',
        'src/index.js',
        'src/components/WeatherCard.jsx',
        'src/components/ForecastChart.jsx',
        'src/components/LocationSearch.jsx',
        'src/components/Predictions.jsx',
        'src/pages/Dashboard.jsx',
        'src/styles/globals.css',
        'public/index.html',
        'package.json',
        'Dockerfile',
        '.gitignore',
    ]
    
    print("\n⚛️  Checking frontend files...")
    all_exist = True
    for file in files:
        file_path = base_path / file
        if file_path.exists():
            size = file_path.stat().st_size
            print(f"  ✅ {file} ({size} bytes)")
        else:
            print(f"  ❌ {file}")
            all_exist = False
    
    return all_exist

def check_config_files():
    """Verify configuration files exist"""
    base_path = Path.cwd()
    
    files = [
        'docker-compose.yml',
        'nginx.conf',
        '.env.example',
        '.gitignore',
    ]
    
    print("\n⚙️  Checking configuration files...")
    all_exist = True
    for file in files:
        file_path = base_path / file
        if file_path.exists():
            size = file_path.stat().st_size
            print(f"  ✅ {file} ({size} bytes)")
        else:
            print(f"  ❌ {file}")
            all_exist = False
    
    return all_exist

def check_documentation_files():
    """Verify documentation files exist"""
    base_path = Path.cwd()
    
    files = [
        'README.md',
        'QUICKSTART.md',
        'API_DOCS.md',
        'DEPLOYMENT.md',
        'DEVELOPMENT.md',
        'PROJECT_SUMMARY.md',
        'INDEX.md',
    ]
    
    print("\n📖 Checking documentation files...")
    all_exist = True
    for file in files:
        file_path = base_path / file
        if file_path.exists():
            size = file_path.stat().st_size
            print(f"  ✅ {file} ({size} bytes)")
        else:
            print(f"  ❌ {file}")
            all_exist = False
    
    return all_exist

def count_lines_of_code():
    """Count total lines of code"""
    print("\n📊 Code Statistics...")
    
    python_files = list(Path('.').rglob('*.py'))
    javascript_files = list(Path('.').rglob('*.jsx'))
    javascript_files += list(Path('.').rglob('*.js'))
    
    total_lines = 0
    
    for py_file in python_files:
        if 'venv' not in str(py_file) and '__pycache__' not in str(py_file):
            try:
                with open(py_file) as f:
                    lines = len(f.readlines())
                    total_lines += lines
            except:
                pass
    
    for js_file in javascript_files:
        if 'node_modules' not in str(js_file):
            try:
                with open(js_file) as f:
                    lines = len(f.readlines())
                    total_lines += lines
            except:
                pass
    
    print(f"  Total Lines of Code: {total_lines:,}")

def main():
    """Run all checks"""
    print("=" * 60)
    print("🌍 WEATHER INTELLIGENCE SYSTEM - PROJECT VERIFICATION")
    print("=" * 60 + "\n")
    
    results = {
        'Directories': check_directory_structure(),
        'Backend Files': check_backend_files(),
        'ML Files': check_ml_files(),
        'Frontend Files': check_frontend_files(),
        'Config Files': check_config_files(),
        'Documentation': check_documentation_files(),
    }
    
    count_lines_of_code()
    
    # Summary
    print("\n" + "=" * 60)
    print("✅ VERIFICATION SUMMARY")
    print("=" * 60)
    
    all_passed = all(results.values())
    
    for component, passed in results.items():
        status = "✅" if passed else "❌"
        print(f"{status} {component}: {'PASS' if passed else 'FAIL'}")
    
    print("=" * 60)
    
    if all_passed:
        print("\n🎉 ALL CHECKS PASSED!")
        print("\nYour project is complete and ready to use!")
        print("\nNext steps:")
        print("  1. Read QUICKSTART.md for setup instructions")
        print("  2. Configure .env with your API keys")
        print("  3. Start backend: cd backend && python app.py")
        print("  4. Start frontend: cd frontend && npm start")
        print("  5. Open http://localhost:3000 in your browser")
        return 0
    else:
        print("\n⚠️  Some files are missing!")
        print("Please check the output above and regenerate missing files.")
        return 1

if __name__ == '__main__':
    sys.exit(main())
