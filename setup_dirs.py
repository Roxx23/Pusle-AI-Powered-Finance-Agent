import os
import sys

# Change to script directory
script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)

# Create all necessary directories
dirs = [
    'backend/app/models',
    'backend/app/services',
    'backend/app/routes',
    'backend/app/utils',
    'frontend/src/components',
    'frontend/src/pages',
    'frontend/src/services',
    'frontend/src/hooks',
    'database'
]

for dir_path in dirs:
    full_path = os.path.join(script_dir, dir_path)
    os.makedirs(full_path, exist_ok=True)
    print(f'✓ Created: {full_path}')

print('\n✅ All directories created successfully!')
