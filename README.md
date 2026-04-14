##🔍 Binary Search Algorithm

This is a simple Python project I created because I recently started getting into the cybersecurity field and analyzing log problems. I wanted to build a way to find items faster and more reliably than a random search, which perfectly demonstrates how the Binary Search algorithm works. You choose a number between 1 and 100, and the program finds it in a sorted list, showing exactly how many iterations it took to get there.

##🧠 Why is Binary Search better than Random Search?

When analyzing large datasets, such as massive cybersecurity logs, efficiency is everything. 

* **Random Search** relies entirely on luck. You might guess the correct position right away, or it might take countless iterations (potentially checking the same wrong spot multiple times). 
* **Linear Search** (checking one by one) is reliable but slow. If you have 1,000,000 logs, it could take up to 1,000,000 checks to find your target.
* **Binary Search** is highly efficient because it uses a divide-and-conquer strategy on a **sorted list**. Every time it makes a check, it eliminates exactly half of the remaining possibilities. 

**The Math behind it:**
Because it halves the search space every time, its time complexity is $O(\log N)$. 
- For 100 items, Binary Search takes a **maximum of 7 steps**.
- For 1,000,000 items (like a massive log file), it takes a **maximum of 20 steps**! 

This guarantees a drastically faster and more reliable result compared to random guessing or linear scanning.

##📋 About the Project

The program creates a list of numbers from 1 to 100 and asks the user for a target number. It uses the binary search algorithm to find the target by repeatedly dividing the search interval in half.

It includes basic error handling to ensure the user inputs a valid integer within the specified range.

##🚀 How to Run
To run this project on your machine, you will need to have Python installed.

Clone this repository or download the `.py` file containing the code.

Open your terminal (or command prompt).

Navigate to the folder where the file is saved.

Run the following command (replace `filename.py` with the name you gave your file):
