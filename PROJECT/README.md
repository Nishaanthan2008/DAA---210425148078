# Student Score Lookup System

## Project Overview

The **Student Score Lookup System** is a complete implementation of the **Interpolation Search** algorithm applied to student management. This project demonstrates how Interpolation Search efficiently finds student scores in a sorted dataset.

### Key Features

- 🔍 **Interpolation Search**: Fast search algorithm optimized for uniformly distributed data
- 📊 **Performance Comparison**: Compare Interpolation Search vs Linear Search
- 📈 **Merit List**: Display students ranked by score
- 🔄 **Full CRUD Operations**: Add, Delete, Update, and Search students
- 📁 **CSV Integration**: All data persists in `students.csv`
- 📋 **Step-by-Step Visualization**: See exactly how Interpolation Search works
- ⚡ **Real-time Performance Metrics**: Measure comparisons and execution time

---

## Project Structure

```
Student Score Lookup System/
├── student_score_lookup.py    # Main application (all code in one file)
├── students.csv               # Student database
└── README.md                  # This file
```

---

## System Architecture

### Classes

#### 1. **Student Class**
Represents a single student record with:
- `roll_no`: Unique roll number
- `name`: Student name
- `score`: Score obtained (0-100)

**Key Methods:**
- `from_csv_row()`: Parse student from CSV row
- `to_csv_row()`: Convert to CSV format
- Comparison operators for score comparison

#### 2. **StudentDatabase Class**
Manages all student data from CSV file.

**Key Responsibilities:**
- Load students from CSV
- Save students to CSV (maintains sorted order)
- Add new students
- Delete students
- Display all students
- Extract score array (for searching)
- Find students by score or roll number
- Generate merit list
- Find students in score range

**Why Sorted by Score?**
Interpolation Search requires data to be sorted. The database automatically sorts all data by score before saving to ensure consistency.

#### 3. **InterpolationSearchEngine Class**
Implements the Interpolation Search algorithm.

**Algorithm Explanation:**

Interpolation Search improves upon Binary Search by estimating the position of the target using linear interpolation:

```
probe = low + ((target - arr[low]) / (arr[high] - arr[low])) * (high - low)
```

**Steps:**
1. Start with low = 0, high = n-1
2. Calculate probe position using interpolation formula
3. Compare arr[probe] with target:
   - If equal → Found!
   - If target < arr[probe] → Search left half (high = probe - 1)
   - If target > arr[probe] → Search right half (low = probe + 1)
4. Repeat until found or bounds cross

**Complexity Analysis:**
- Best Case: O(1) - Element at calculated position
- Average Case: O(log log n) - For uniformly distributed data
- Worst Case: O(n) - When data is highly skewed

**Advantages:**
- Faster than Binary Search for uniformly distributed data
- Good for large datasets
- Only requires comparison operations

**Limitations:**
- Requires sorted data
- Performs poorly on skewed data
- More comparisons per step than Binary Search (might use divisions)

#### 4. **LinearSearchEngine Class**
Simple linear search implementation for comparison.

**Complexity: O(n) - examines every element**

#### 5. **StudentScoreLookup Class**
Main application class providing menu-driven interface.

**Features:**
- Display all students
- Search by score
- Step-by-step search visualization
- Algorithm comparison
- Score range queries
- Merit list generation
- Add/Delete students

---

## CSV File Format

**File:** `students.csv`

```csv
RollNo,Name,Score
101,Aarav Sharma,35
102,Bharti Singh,42
103,Chirag Patel,50
...
```

**Data Handling:**
- ✅ Automatically loaded at startup
- ✅ Sorted by score (required for Interpolation Search)
- ✅ Automatically saved after add/delete operations
- ✅ No hardcoded data in Python code
- ✅ Persistent storage across sessions

---

## Menu Options

```
1. Display All Students
   - Shows all students sorted by score (ascending)
   - Lists RollNo, Name, and Score for each student

2. Search Student by Score
   - Find all students with a specific score
   - Returns multiple results if multiple students have same score

3. Show Step-by-Step Search Process
   - Visualizes Interpolation Search algorithm step-by-step
   - Shows probe positions, comparisons, and decisions
   - Displays all search steps before final result

4. Compare Interpolation vs Linear Search
   - Searches using both algorithms
   - Compares number of comparisons
   - Shows execution time for both
   - Calculates efficiency improvement

5. Display Students in Score Range
   - Enter minimum and maximum score
   - Shows all students within that range
   - Results are sorted by score

6. Display Merit List
   - Shows students ranked by score (highest first)
   - Displays rank, roll number, name, and score

7. Add Student
   - Add new student to the system
   - Validates roll number uniqueness
   - Validates score range (0-100)
   - Automatically saves to CSV

8. Delete Student
   - Remove student by roll number
   - Updates CSV file
   - Shows confirmation message

9. Exit
   - Gracefully exits the application

```

---

## Usage Instructions

### Prerequisites
- Python 3.6 or higher
- No external libraries required (uses only `csv` and `time` from standard library)

### Running the Application

```bash
python student_score_lookup.py
```

### Example Usage

**Example 1: Search for a score**
```
Enter your choice (1-9): 2
Enter score to search: 72
✓ Found 1 student(s) with score 72:
  Roll:   106 | Name: Farhan Khan         | Score:  72
```

**Example 2: Step-by-step search**
```
Enter your choice (1-9): 3
Enter score to search: 65
Step 1:
  Low: 0, High: 13, Probe: 7
  Value at probe: 87, Status: Target is less, search left
Step 2:
  Low: 0, High: 6, Probe: 3
  Value at probe: 58, Status: Target is greater, search right
Step 3:
  Low: 4, High: 6, Probe: 5
  Value at probe: 65, Status: Found!
✓ Score FOUND at index 5
  Roll:   105 | Name: Esha Gupta          | Score:  65
Total comparisons: 3
```

**Example 3: Compare algorithms**
```
Enter your choice (1-9): 4
Enter score to search: 80

COMPARISON: INTERPOLATION SEARCH vs LINEAR SEARCH
Searching for score: 80
Total scores in database: 14

Interpolation Search:
  Result: Found
  Comparisons: 2
  Time taken: 0.001234 ms

Linear Search:
  Result: Found
  Comparisons: 7
  Time taken: 0.002567 ms

Comparison:
✓ Interpolation Search is 71.4% more efficient
```

---

## Data Flow

```
┌─────────────────────────────────────────┐
│   StudentScoreLookup (Main App)         │
└──────────┬──────────────────────────────┘
           │
           ├─→ StudentDatabase ────→ students.csv (Read/Write)
           │       │
           │       ├─→ Load students
           │       ├─→ Sort by score (required!)
           │       ├─→ Save back to CSV
           │       └─→ Return score array
           │
           ├─→ InterpolationSearchEngine
           │       │
           │       ├─→ Get sorted scores from DB
           │       ├─→ Perform interpolation search
           │       └─→ Return result + metrics
           │
           └─→ LinearSearchEngine
                   │
                   ├─→ Get scores from DB
                   ├─→ Perform linear search
                   └─→ Return result + metrics
```

---

## Important Implementation Details

### 1. Sorted Order Requirement
- ✅ All students are automatically sorted by score
- ✅ Sorting happens when loading from CSV
- ✅ Sorting happens before saving to CSV
- ✅ This ensures Interpolation Search always works correctly

### 2. CSV Persistence
- ✅ All data comes from `students.csv`
- ✅ No hardcoded student data
- ✅ Changes persist across sessions
- ✅ Automatic save after add/delete operations

### 3. Error Handling
- ✅ Validates input ranges (score 0-100)
- ✅ Checks for duplicate roll numbers
- ✅ Handles missing CSV file gracefully
- ✅ Skips invalid rows in CSV
- ✅ User-friendly error messages

### 4. Performance Metrics
- ✅ Counts comparisons for each search
- ✅ Measures execution time
- ✅ Shows step-by-step algorithm trace
- ✅ Compares Interpolation vs Linear Search

---

## Algorithm Deep Dive

### Interpolation Search Step-by-Step Example

**Dataset:** [35, 42, 42, 50, 51, 58, 59, 65, 66, 72, 73, 80, 87, 88]

**Searching for: 65**

```
Step 1: 
  Range: [35 ... 88]
  Formula: 0 + ((65-35)/(88-35)) * 13 = 7.8 ≈ 7
  Check position 7: Value = 65 ✓ FOUND!
  Comparisons: 1

Alternative: If score was 72
  Step 1:
    Range: [35 ... 88]
    Probe = 9, Value = 72 ✓ FOUND!
    Comparisons: 1

Alternative: If score was 51
  Step 1:
    Range: [35 ... 88]
    Probe = 4, Value = 51 ✓ FOUND!
    Comparisons: 1
```

### Why Interpolation Search is Faster

For uniformly distributed data:
- **Binary Search**: Always eliminates half → O(log n)
- **Interpolation**: Estimates exact position → O(log log n)

Example with 1 million elements:
- Binary Search: ~20 comparisons
- Interpolation: ~5-6 comparisons (for uniform data)

---

## Testing Recommendations

### Test Case 1: Add Multiple Students
```
- Add: Roll 201, Name "Ram Kumar", Score 95
- Add: Roll 202, Name "Priya Singh", Score 45
- Verify CSV is sorted by score
- Verify search works on new students
```

### Test Case 2: Search Performance
```
- Search minimum score (35)
- Search maximum score (88)
- Search middle score (65)
- Compare comparisons for each
```

### Test Case 3: Merit List
```
- Generate merit list
- Verify order is highest to lowest
- Check all students are included
```

### Test Case 4: Score Range
```
- Query range [40, 70]
- Verify all returned students are in range
- Check count matches expected
```

### Test Case 5: Delete and Persist
```
- Delete a student
- Verify removed from CSV
- Restart application
- Verify deletion persisted
```

---

## Common Issues and Solutions

| Issue | Solution |
|-------|----------|
| `students.csv not found` | Run program once; it will load with empty DB. Add students using option 7. |
| `No comparisons shown` | Ensure score exists in dataset or check search implementation. |
| `Interpolation slower than Linear` | Normal for very small datasets (< 20 elements). Interpolation scales better. |
| `Data not sorted` | Database automatically sorts before saving. Check for CSV corruption. |
| `Duplicate roll numbers` | System prevents adding duplicate roll numbers. Delete old one first. |

---

## Educational Value

This project is ideal for learning:

✅ **Algorithms**: Understand Interpolation Search deeply
✅ **Data Structures**: Work with Student objects and arrays
✅ **File I/O**: CSV reading/writing in Python
✅ **Object-Oriented Programming**: Class design and inheritance
✅ **Performance Analysis**: Measure and compare algorithms
✅ **Software Design**: Separation of concerns, clean architecture
✅ **User Interaction**: Menu-driven console application

---

## Complexity Analysis

### Space Complexity

```
Student Class: O(1) per student → O(n) total
StudentDatabase: O(n) for all students
InterpolationSearchEngine: O(1) auxiliary space
```

### Time Complexity

| Operation | Time | Notes |
|-----------|------|-------|
| Load from CSV | O(n log n) | Loading + sorting |
| Display all | O(n log n) | Sorting in display |
| Search | O(log log n) average | Interpolation for uniform data |
| Add student | O(n log n) | Sort during save |
| Delete student | O(n log n) | Sort during save |
| Merit list | O(n log n) | Sorting required |

---

## Sample Data

The included `students.csv` has 14 students with:
- Uniformly distributed scores from 35 to 88
- Mix of common Indian names
- Valid roll numbers (101-114)
- Ready to use for testing

---

## Modifications and Extensions

### To add more features:

1. **Average Score**: Modify StudentDatabase to calculate average
2. **Percentile Calculation**: Add percentile rank calculation
3. **Search by Name**: Implement binary search on name
4. **Batch Import**: Read multiple student records
5. **Export to PDF**: Generate student reports
6. **Statistics**: Calculate mean, median, standard deviation

---

## License and Credits

This project is created for educational purposes as part of Data Structures and Algorithms coursework.

**Topics Covered:**
- Searching Algorithms
- Sorting Algorithms
- Object-Oriented Design
- File I/O Operations
- Performance Analysis

---

## Author Notes

This implementation emphasizes:
- **Clean Code**: Clear class structure and documentation
- **Real-World Application**: Uses CSV for persistent storage
- **Performance Metrics**: Shows practical difference between algorithms
- **User Experience**: Intuitive menu-driven interface
- **Educational Value**: Suitable for college practicals and viva

---

## Frequently Asked Questions

**Q: Why use Interpolation Search instead of Binary Search?**
A: For uniformly distributed data, Interpolation Search averages O(log log n) vs O(log n) for Binary Search. This example demonstrates that concept.

**Q: What happens if I delete all students?**
A: CSV file remains but becomes empty. You can add new students anytime.

**Q: Can I run this on Python 2?**
A: No. This code uses Python 3.6+ features (f-strings, etc.).

**Q: How do I backup student data?**
A: Simply copy the `students.csv` file to a safe location.

**Q: What if I manually edit students.csv?**
A: Ensure it remains sorted by Score column (ascending). Otherwise, Interpolation Search may not work correctly.

---

## Running on Different Platforms

**Linux/Mac:**
```bash
python3 student_score_lookup.py
```

**Windows:**
```bash
python student_score_lookup.py
```

---

**Good luck with your Data Structures practical! 🎓**
