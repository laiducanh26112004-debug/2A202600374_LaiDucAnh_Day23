import subprocess
result = subprocess.run(["D:\\anaconda\\python.exe", "-m", "ruff", "check", "src", "tests"], 
                       capture_output=True, text=True)
lines = result.stdout.split('\n')

# Count errors by type
errors_by_file = {}
for line in lines:
    if line.startswith("E501"):
        # Extract file path
        if "src" in line or "tests" in line:
            parts = line.split(" --> ")
            if len(parts) > 1:
                file_path = parts[1].split(":")[0]
                if file_path not in errors_by_file:
                    errors_by_file[file_path] = []
                errors_by_file[file_path].append(line)

print("E501 errors by file:")
for file, errors in errors_by_file.items():
    print(f"\n{file}: {len(errors)} errors")
    for e in errors[:3]:
        print(f"  {e}")
