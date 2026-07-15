"""
Student Score Lookup System using Interpolation Search
========================================================
This project implements Interpolation Search to efficiently find student scores.
All student data is stored in students.csv and loaded dynamically at runtime.

Author: Data Structures Practical
Date: 2024
"""

import csv
import time
from pathlib import Path

class Student:
    """
    Represents a single student record.
    
    Attributes:
        roll_no (int): Unique roll number of the student
        name (str): Name of the student
        score (int): Score obtained by the student
    """
    
    def __init__(self, roll_no, name, score):
        """
        Initialize a Student object.
        
        Args:
            roll_no (int): Roll number
            name (str): Student name
            score (int): Student score
        """
        self.roll_no = roll_no
        self.name = name
        self.score = score
    
    def __repr__(self):
        """String representation of student record."""
        return f"Roll: {self.roll_no:3d} | Name: {self.name:15s} | Score: {self.score:3d}"
    
    def __eq__(self, other):
        """Check if two students have the same score."""
        if isinstance(other, Student):
            return self.score == other.score
        return self.score == other
    
    def __lt__(self, other):
        """Compare students by score (less than)."""
        if isinstance(other, Student):
            return self.score < other.score
        return self.score < other
    
    def __gt__(self, other):
        """Compare students by score (greater than)."""
        if isinstance(other, Student):
            return self.score > other.score
        return self.score > other
    
    def to_csv_row(self):
        """Convert student to CSV row format."""
        return [str(self.roll_no), self.name, str(self.score)]
    
    @staticmethod
    def from_csv_row(row):
        """Create Student object from CSV row."""
        return Student(int(row[0]), row[1], int(row[2]))


# ============================================================================
# CLASS: StudentDatabase
# ============================================================================
class StudentDatabase:
    """
    Manages student data stored in CSV file.
    
    Responsibilities:
    - Load students from CSV file
    - Save students back to CSV file
    - Display all students
    - Extract scores for searching
    - Add new students
    - Delete students
    - Keep data sorted by score (required for Interpolation Search)
    """
    
    def __init__(self, csv_file="students.csv"):
        """
        Initialize StudentDatabase.
        
        Args:
            csv_file (str): Path to the CSV file containing student data
        """
        self.csv_file = csv_file
        self.students = []
        self.load_from_csv()
    
    def load_from_csv(self):
        """
        Load all students from CSV file.
        Creates empty list if file doesn't exist.
        """
        try:
            if Path(self.csv_file).exists():
                self.students = []
                with open(self.csv_file, 'r', newline='') as file:
                    reader = csv.reader(file)
                    header = next(reader, None)  # Skip header row
                    if header is None:
                        print(f"Warning: {self.csv_file} is empty or has no header.")
                        return
                    
                    for row in reader:
                        if row:  # Skip empty rows
                            try:
                                student = Student.from_csv_row(row)
                                self.students.append(student)
                            except (ValueError, IndexError) as e:
                                print(f"Warning: Skipping invalid row: {row}. Error: {e}")
                
                # Sort by score (required for Interpolation Search)
                self.students.sort(key=lambda s: s.score)
            else:
                print(f"File {self.csv_file} not found. Starting with empty database.")
                self.students = []
        except Exception as e:
            print(f"Error loading CSV: {e}")
            self.students = []
    
    def save_to_csv(self):
        """
        Save all students back to CSV file.
        Ensures data is sorted by score before saving (required for Interpolation Search).
        """
        try:
            # Sort by score before saving
            self.students.sort(key=lambda s: s.score)
            
            with open(self.csv_file, 'w', newline='') as file:
                writer = csv.writer(file)
                # Write header
                writer.writerow(['RollNo', 'Name', 'Score'])
                # Write all student records
                for student in self.students:
                    writer.writerow(student.to_csv_row())
            print(f"✓ Data saved successfully to {self.csv_file}")
        except Exception as e:
            print(f"Error saving to CSV: {e}")
    
    def get_all_students(self):
        """
        Return all students sorted by score.
        
        Returns:
            list: List of Student objects
        """
        return sorted(self.students, key=lambda s: s.score)
    
    def get_scores_array(self):
        """
        Extract only scores from students for searching.
        Returns scores in sorted order (required for Interpolation Search).
        
        Returns:
            list: List of integers representing student scores
        """
        return [student.score for student in self.get_all_students()]
    
    def get_student_by_roll(self, roll_no):
        """
        Find student by roll number.
        
        Args:
            roll_no (int): Roll number to search
            
        Returns:
            Student: Student object if found, None otherwise
        """
        for student in self.students:
            if student.roll_no == roll_no:
                return student
        return None
    
    def get_students_by_score(self, score):
        """
        Find all students with a specific score.
        
        Args:
            score (int): Score to search
            
        Returns:
            list: List of Student objects with matching score
        """
        return [s for s in self.students if s.score == score]
    
    def add_student(self, roll_no, name, score):
        """
        Add a new student to the database.
        Automatically saves to CSV and maintains sorted order.
        
        Args:
            roll_no (int): Roll number
            name (str): Student name
            score (int): Student score
            
        Returns:
            bool: True if added successfully, False if roll_no already exists
        """
        # Check if roll_no already exists
        if self.get_student_by_roll(roll_no):
            print(f"✗ Error: Roll number {roll_no} already exists!")
            return False
        
        # Validate score
        if not (0 <= score <= 100):
            print("✗ Error: Score must be between 0 and 100!")
            return False
        
        # Add new student
        new_student = Student(roll_no, name, score)
        self.students.append(new_student)
        
        # Save to CSV (also sorts by score)
        self.save_to_csv()
        print(f"✓ Student {name} (Roll: {roll_no}) added successfully!")
        return True
    
    def delete_student(self, roll_no):
        """
        Delete a student by roll number.
        Automatically updates CSV file.
        
        Args:
            roll_no (int): Roll number of student to delete
            
        Returns:
            bool: True if deleted successfully, False if not found
        """
        original_count = len(self.students)
        self.students = [s for s in self.students if s.roll_no != roll_no]
        
        if len(self.students) < original_count:
            self.save_to_csv()
            print(f"✓ Student with roll number {roll_no} deleted successfully!")
            return True
        else:
            print(f"✗ Error: Student with roll number {roll_no} not found!")
            return False
    
    def display_all_students(self):
        """Display all students in sorted order by score."""
        if not self.students:
            print("\n✗ No students found in database!")
            return
        
        print("\n" + "="*60)
        print("ALL STUDENTS (Sorted by Score)")
        print("="*60)
        for student in self.get_all_students():
            print(student)
        print("="*60)
        print(f"Total Students: {len(self.students)}")
    
    def get_score_range(self, min_score, max_score):
        """
        Get all students within a score range.
        
        Args:
            min_score (int): Minimum score (inclusive)
            max_score (int): Maximum score (inclusive)
            
        Returns:
            list: List of Student objects within the range
        """
        return [s for s in self.get_all_students() 
                if min_score <= s.score <= max_score]
    
    def get_merit_list(self):
        """
        Get merit list (students sorted by score in descending order).
        
        Returns:
            list: List of Student objects sorted by score (highest first)
        """
        return sorted(self.students, key=lambda s: s.score, reverse=True)


# ============================================================================
# CLASS: InterpolationSearchEngine
# ============================================================================
class InterpolationSearchEngine:
    """
    Implements Interpolation Search algorithm for finding scores.
    
    Interpolation Search is an improved variant of Binary Search.
    It works well for uniformly distributed sorted data.
    
    Time Complexity:
    - Best Case: O(1)
    - Average Case: O(log log n)
    - Worst Case: O(n)
    
    Space Complexity: O(1)
    """
    
    def __init__(self, scores_array):
        """
        Initialize Interpolation Search Engine.
        
        Args:
            scores_array (list): Sorted array of scores (must be sorted!)
        """
        self.scores = scores_array
        self.comparisons = 0
        self.search_steps = []
    
    def search(self, target):
        """
        Perform Interpolation Search to find target score.
        
        Algorithm:
        1. Calculate probe position using linear interpolation formula:
           probe = low + ((target - arr[low]) / (arr[high] - arr[low])) * (high - low)
        2. Compare target with arr[probe]
        3. If equal, target found
        4. If target < arr[probe], search left half
        5. If target > arr[probe], search right half
        6. Repeat until found or bounds crossed
        
        Args:
            target (int): Score to search
            
        Returns:
            int: Index if found, -1 otherwise
        """
        self.comparisons = 0
        self.search_steps = []
        
        low = 0
        high = len(self.scores) - 1
        step = 0
        
        while low <= high and target >= self.scores[low] and target <= self.scores[high]:
            # Avoid division by zero
            if self.scores[high] == self.scores[low]:
                if self.scores[low] == target:
                    self.comparisons += 1
                    self.search_steps.append({
                        'step': step,
                        'low': low,
                        'high': high,
                        'probe': low,
                        'value': self.scores[low],
                        'target': target,
                        'status': 'Found!'
                    })
                    return low
                else:
                    break
            
            # Interpolation formula to calculate probe position
            probe = low + int((target - self.scores[low]) / 
                            (self.scores[high] - self.scores[low]) * 
                            (high - low))
            
            # Ensure probe is within bounds
            probe = max(low, min(probe, high))
            
            self.comparisons += 1
            step += 1
            
            # Determine comparison status
            if self.scores[probe] == target:
                status = "Found!"
                self.search_steps.append({
                    'step': step,
                    'low': low,
                    'high': high,
                    'probe': probe,
                    'value': self.scores[probe],
                    'target': target,
                    'status': status
                })
                return probe
            elif self.scores[probe] < target:
                status = "Target is greater, search right"
                low = probe + 1
            else:
                status = "Target is less, search left"
                high = probe - 1
            
            self.search_steps.append({
                'step': step,
                'low': low - (probe + 1 if self.scores[probe] < target else 0),
                'high': high + (0 if self.scores[probe] < target else probe + 1),
                'probe': probe,
                'value': self.scores[probe],
                'target': target,
                'status': status
            })
        
        # Target not found
        self.comparisons += 1
        return -1
    
    def get_comparisons(self):
        """Return number of comparisons made in last search."""
        return self.comparisons
    
    def get_search_steps(self):
        """Return detailed steps of last search."""
        return self.search_steps


# ============================================================================
# CLASS: LinearSearchEngine (for comparison)
# ============================================================================
class LinearSearchEngine:
    """
    Implements Linear Search for comparison with Interpolation Search.
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    
    def __init__(self, scores_array):
        """
        Initialize Linear Search Engine.
        
        Args:
            scores_array (list): Array of scores
        """
        self.scores = scores_array
        self.comparisons = 0
    
    def search(self, target):
        """
        Perform Linear Search.
        
        Args:
            target (int): Score to search
            
        Returns:
            int: Index if found, -1 otherwise
        """
        self.comparisons = 0
        for i in range(len(self.scores)):
            self.comparisons += 1
            if self.scores[i] == target:
                return i
        return -1
    
    def get_comparisons(self):
        """Return number of comparisons made in last search."""
        return self.comparisons


# ============================================================================
# CLASS: StudentScoreLookup
# ============================================================================
class StudentScoreLookup:
    """
    Main application class that provides menu-driven interface for student lookup.
    
    Integrates StudentDatabase, InterpolationSearchEngine, and LinearSearchEngine
    to provide comprehensive student management and search capabilities.
    """
    
    def __init__(self, csv_file="students.csv"):
        """
        Initialize the Student Score Lookup System.
        
        Args:
            csv_file (str): Path to CSV file with student data
        """
        self.db = StudentDatabase(csv_file)
        print(f"✓ Database loaded with {len(self.db.students)} students")
    
    def display_menu(self):
        """Display main menu options."""
        print("\n" + "="*60)
        print("STUDENT SCORE LOOKUP SYSTEM")
        print("="*60)
        print("1. Display All Students")
        print("2. Search Student by Score")
        print("3. Show Step-by-Step Search Process")
        print("4. Compare Interpolation vs Linear Search")
        print("5. Display Students in Score Range")
        print("6. Display Merit List")
        print("7. Add Student")
        print("8. Delete Student")
        print("9. Exit")
        print("="*60)
    
    def option_1_display_all(self):
        """Option 1: Display all students."""
        self.db.display_all_students()
    
    def option_2_search_by_score(self):
        """Option 2: Search student by score."""
        try:
            score = int(input("\nEnter score to search: "))
            if not (0 <= score <= 100):
                print("✗ Error: Score must be between 0 and 100!")
                return
            
            students = self.db.get_students_by_score(score)
            
            if students:
                print(f"\n✓ Found {len(students)} student(s) with score {score}:")
                for student in students:
                    print(f"  {student}")
            else:
                print(f"✗ No student found with score {score}")
        except ValueError:
            print("✗ Error: Please enter a valid integer!")
    
    def option_3_step_by_step(self):
        """Option 3: Show step-by-step interpolation search process."""
        try:
            score = int(input("\nEnter score to search: "))
            if not (0 <= score <= 100):
                print("✗ Error: Score must be between 0 and 100!")
                return
            
            scores = self.db.get_scores_array()
            if not scores:
                print("✗ No scores in database!")
                return
            
            engine = InterpolationSearchEngine(scores)
            result = engine.search(score)
            
            print("\n" + "="*70)
            print("INTERPOLATION SEARCH - STEP BY STEP")
            print("="*70)
            print(f"Searching for score: {score}")
            print(f"Sorted scores: {scores}\n")
            
            for step in engine.get_search_steps():
                print(f"Step {step['step']}:")
                print(f"  Low: {step['low']}, High: {step['high']}, "
                      f"Probe: {step['probe']}")
                print(f"  Value at probe: {step['value']}, Status: {step['status']}")
            
            print("\n" + "-"*70)
            if result != -1:
                print(f"✓ Score FOUND at index {result}")
                students = self.db.get_students_by_score(score)
                for student in students:
                    print(f"  {student}")
            else:
                print(f"✗ Score NOT FOUND")
            
            print(f"Total comparisons: {engine.get_comparisons()}")
            print("="*70)
        except ValueError:
            print("✗ Error: Please enter a valid integer!")
    
    def option_4_compare_searches(self):
        """Option 4: Compare Interpolation Search vs Linear Search."""
        try:
            score = int(input("\nEnter score to search: "))
            if not (0 <= score <= 100):
                print("✗ Error: Score must be between 0 and 100!")
                return
            
            scores = self.db.get_scores_array()
            if not scores:
                print("✗ No scores in database!")
                return
            
            print("\n" + "="*70)
            print("COMPARISON: INTERPOLATION SEARCH vs LINEAR SEARCH")
            print("="*70)
            print(f"Searching for score: {score}")
            print(f"Total scores in database: {len(scores)}\n")
            
            # Interpolation Search
            interp_engine = InterpolationSearchEngine(scores)
            start = time.time()
            interp_result = interp_engine.search(score)
            interp_time = time.time() - start
            interp_comparisons = interp_engine.get_comparisons()
            
            # Linear Search
            linear_engine = LinearSearchEngine(scores)
            start = time.time()
            linear_result = linear_engine.search(score)
            linear_time = time.time() - start
            linear_comparisons = linear_engine.get_comparisons()
            
            # Display results
            print("Interpolation Search:")
            print(f"  Result: {'Found' if interp_result != -1 else 'Not Found'}")
            print(f"  Comparisons: {interp_comparisons}")
            print(f"  Time taken: {interp_time*1000:.6f} ms")
            
            print("\nLinear Search:")
            print(f"  Result: {'Found' if linear_result != -1 else 'Not Found'}")
            print(f"  Comparisons: {linear_comparisons}")
            print(f"  Time taken: {linear_time*1000:.6f} ms")
            
            print("\nComparison:")
            if interp_comparisons < linear_comparisons:
                efficiency = ((linear_comparisons - interp_comparisons) / 
                            linear_comparisons * 100)
                print(f"✓ Interpolation Search is {efficiency:.1f}% more efficient")
            elif interp_comparisons > linear_comparisons:
                print(f"✗ Interpolation Search is less efficient (worse case)")
            else:
                print(f"= Both searches made equal comparisons")
            
            print("="*70)
        except ValueError:
            print("✗ Error: Please enter a valid integer!")
    
    def option_5_score_range(self):
        """Option 5: Display students in a score range."""
        try:
            min_score = int(input("\nEnter minimum score: "))
            max_score = int(input("Enter maximum score: "))
            
            if not (0 <= min_score <= 100 and 0 <= max_score <= 100):
                print("✗ Error: Scores must be between 0 and 100!")
                return
            
            if min_score > max_score:
                min_score, max_score = max_score, min_score
            
            students = self.db.get_score_range(min_score, max_score)
            
            if students:
                print(f"\n✓ Found {len(students)} student(s) in range [{min_score}, {max_score}]:")
                print("="*60)
                for student in students:
                    print(student)
                print("="*60)
            else:
                print(f"✗ No students found in range [{min_score}, {max_score}]")
        except ValueError:
            print("✗ Error: Please enter valid integers!")
    
    def option_6_merit_list(self):
        """Option 6: Display merit list (highest scores first)."""
        merit_list = self.db.get_merit_list()
        
        if not merit_list:
            print("\n✗ No students found!")
            return
        
        print("\n" + "="*60)
        print("MERIT LIST (Ranked by Score - Highest to Lowest)")
        print("="*60)
        for rank, student in enumerate(merit_list, 1):
            print(f"{rank:2d}. {student}")
        print("="*60)
    
    def option_7_add_student(self):
        """Option 7: Add a new student."""
        try:
            print("\n--- Add New Student ---")
            roll_no = int(input("Enter roll number: "))
            name = input("Enter student name: ").strip()
            score = int(input("Enter score (0-100): "))
            
            if not name:
                print("✗ Error: Name cannot be empty!")
                return
            
            self.db.add_student(roll_no, name, score)
        except ValueError:
            print("✗ Error: Please enter valid input!")
    
    def option_8_delete_student(self):
        """Option 8: Delete a student."""
        try:
            roll_no = int(input("\nEnter roll number to delete: "))
            self.db.delete_student(roll_no)
        except ValueError:
            print("✗ Error: Please enter a valid roll number!")
    
    def run(self):
        """Main application loop."""
        print("\n" + "="*60)
        print("Welcome to Student Score Lookup System!")
        print("="*60)
        
        while True:
            self.display_menu()
            choice = input("\nEnter your choice (1-9): ").strip()
            
            if choice == '1':
                self.option_1_display_all()
            elif choice == '2':
                self.option_2_search_by_score()
            elif choice == '3':
                self.option_3_step_by_step()
            elif choice == '4':
                self.option_4_compare_searches()
            elif choice == '5':
                self.option_5_score_range()
            elif choice == '6':
                self.option_6_merit_list()
            elif choice == '7':
                self.option_7_add_student()
            elif choice == '8':
                self.option_8_delete_student()
            elif choice == '9':
                print("\n✓ Thank you for using Student Score Lookup System!")
                print("Goodbye!\n")
                break
            else:
                print("✗ Error: Invalid choice! Please enter a number between 1 and 9.")
            
            input("\nPress Enter to continue...")


# ============================================================================
# MAIN ENTRY POINT
# ============================================================================
if __name__ == "__main__":
    app = StudentScoreLookup("students.csv",)
    app.run()
