import subprocess
result = subprocess.run(["D:\\anaconda\\python.exe", "-m", "ruff", "check", "src", "tests"], 
                       capture_output=True, text=True)
lines = result.stdout.split('\n')
print(f"Total output lines: {len(lines)}")

# Count errors
errors = [l for l in lines if l.startswith("E")]
warnings = [l for l in lines if l.startswith("W")]
print(f"\nErrors: {len(errors)}")
print(f"Warnings: {len(warnings)}")

if errors:
    print("\nFirst 5 errors:")
    for e in errors[:5]:
        print(e)
