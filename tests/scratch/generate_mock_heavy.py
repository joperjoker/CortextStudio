import os

mock_dir = os.path.join("src", "mock_heavy")
os.makedirs(mock_dir, exist_ok=True)

for i in range(50):
    file_path = os.path.join(mock_dir, f"module_{i}.py")
    with open(file_path, "w") as f:
        # Cross file imports
        if i > 0:
            f.write(f"import module_{i-1}\n\n")
        
        for c in range(20):
            f.write(f"class DummyClass_{c}:\n")
            f.write(f"    def dummy_method_{c}(self):\n")
            f.write(f"        pass\n\n")

print(f"Generated {mock_dir} with 50 files.")
