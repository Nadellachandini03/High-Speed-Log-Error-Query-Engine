High-Speed Log & Error Query Engine

A fault-tolerant log parsing and indexing system built in Python that processes large server log files and retrieves error occurrences in O(1) lookup time.

🚀 Features

• Fast Log Parsing: Reads and categorizes server logs (INFO, WARNING, ERROR) efficiently.
• O(1) Hash Map Indexing: Uses Python dictionaries to map error types to exact line numbers for instant search.
• Error Analytics: Identifies and ranks the most frequent system errors.

🛠️ Tech Stack

• Language: Python 3.x
• Data Structures: Hash Maps (Dictionaries), Lists, Sets
• Concepts: File Handling, Time & Space Complexity Optimization

📂 Project Structure

• analyzer.py - Core logic for parsing, indexing, and querying logs.
• server.log - Sample dataset containing server log entries.

💻 How to Run Locally

1. Clone the repository:bash
git clone git clone https://github.com
Use code with caution.
2. Navigate to the project folder:bash
cd log-query-engine
Use code with caution.
3. Run the Python script:bash
analyzer.py
Use code with caution.

📊 Example Output

text
=== Log Analysis Summary ===
Total INFO: 5 | Total WARNING: 2 | Total ERROR: 4

=== Detailed Error Report ===
[Line 3] Payment gateway timeout for Order_9001
[Line 6] Database connection failed during checkout
[Line 8] Payment gateway timeout for Order_9003
[Line 10] Out of stock exception for Product_889
Use code with caution.
