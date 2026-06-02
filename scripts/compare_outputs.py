import sys

def compare_files(file1, file2):
    with open(file1, 'r') as f1, open(file2, 'r') as f2:
        content1 = f1.read()
        content2 = f2.read()
    
    # Very basic comparison for now
    if content1 == content2:
        print("Files match!")
        sys.exit(0)
    else:
        print("Files differ.")
        # Print a diff or simple feedback
        sys.exit(1)

if __name__ == "__main__":
    file1 = "output/demo_es.html"
    file2 = "expected_output/demo_es.html"
    compare_files(file1, file2)
