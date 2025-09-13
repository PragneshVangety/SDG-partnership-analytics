import os

print("Files in main folder:")
for file in os.listdir('.'):
    print(f"  {file}")

print("\nChecking if data folder exists...")
if os.path.exists('data'):
    print("✅ data folder exists")
    if os.path.exists('data/raw'):
        print("✅ data/raw folder exists")
        print("Files in data/raw:")
        for file in os.listdir('data/raw'):
            print(f"  {file}")
    else:
        print("❌ data/raw folder missing")
else:
    print("❌ data folder missing")