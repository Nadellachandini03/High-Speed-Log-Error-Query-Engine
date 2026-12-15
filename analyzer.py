
def analyze_logs(file_path):
    log_index = {
        "INFO": [],
        "WARNING": [],
        "ERROR": []
    }
    
    error_messages = []

    try:
        with open(file_path, "r") as file:
            for line_num, line in enumerate(file, start=1):
                parts = line.strip().split(" ")
                if len(parts) < 4:
                    continue
                
                level = parts[2]
                message = " ".join(parts[3:])

                if level in log_index:
                    log_index[level].append(line_num)
                
                if level == "ERROR":
                    error_messages.append((line_num, message))

        
        print("=== Log Analysis Summary ===")
        for level, lines in log_index.items():
            print(f"Total {level}: {len(lines)} | Line Numbers: {lines}")

    
        print("\n=== Detailed Error Report ===")
        for line_num, msg in error_messages:
            print(f"[Line {line_num}] {msg}")

    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found.")

if __name__ == "__main__":
    analyze_logs("server.log")
