#!/usr/bin/env python3
"""Lab: Stress-Test Your Code: Timing & Efficiency
GitBook Quest 1.9: Lookups Matter

HOW TO RUN
    Open a terminal in this file's folder and run:
        python3 stress-test-timing-practice_STUDENT.py
    Or make it executable once:
        chmod +x stress-test-timing-practice_STUDENT.py
    and from then on run it directly:
        ./stress-test-timing-practice_STUDENT.py
    The first line, #!/usr/bin/env python3 (the "shebang"), is what
    makes ./ work. python3 <file> ignores it as a comment.

ANSWER EVERYTHING IN THIS FILE
    - Code goes under each step's banner.
    - Written answers go in # comments under each "# Your answer:"
      line.
    - Run the file after every change. It runs top to bottom, so a
      later step can use anything an earlier step made.

HINTS live in the worksheet (LiveLabOverview&Steps.md), collapsed
under each step. Open one only when you are stuck.

SUBMIT
    Commit this file (you may rename it stress-test-timing-practice.py) to your own data
    challenge repo, inside your Module 1 folder. Paste its direct GitHub URL
    into the LMS.
"""

# ===== Step 1: Generate Batches of Your Own Day 15 Class at Three Sizes (10, 1,000, and 100,000) =====
# Use your own class from Day 15's lab - your batch should be full of YOUR
# objects, not a shared template's.

<<<<<<< HEAD
=======
import random
class LibraryTool:
    def __init__(self, tool_name, quantity_available, requires_inspection) :
        self.tool_name = tool_name
        self.quantity_available = quantity_available
        self.requires_inspection = requires_inspection


    def is_available(self):
        return self.quantity_available > 0

def make_batch(size):
        tools = []
        for i in range(size):
            tools.append(LibraryTool(f"Tool{i}", random.randint(0,5), random.choice([True, False])))
        return tools

small_batch = make_batch(10)
medium_batch = make_batch(1000)
large_batch = make_batch(100000)
>>>>>>> 6bd0d99 (removed spaces)
# TODO: Generate Batches of Your Own Day 15 Class at Three Sizes (10, 1,000, and 100,000)

# ===== Step 2: Write Two Searches Over That Batch - a Linear Scan and a Dict Lookup - and Confirm They Agree =====
# Same two functions Day 16's lecture wrote over SupplyItem - now over your
# own class and a much bigger batch.

<<<<<<< HEAD
# TODO: Write Two Searches Over That Batch - a Linear Scan and a Dict Lookup - and Confirm They Agree
=======
def build_lookup(tools):
    return{tool.tool_name: tool for tool in tools}

lookup = build_lookup(large_batch)
print(find_by_name_linear(large_batch, "Tool99999").tool_name)
print(lookup.get("Tool99999").tool_name)
>>>>>>> 6bd0d99 (removed spaces)

# ===== Step 3: Put a Stopwatch on Both Searches at All Three Sizes and Record the Numbers =====
# Predict the pattern before running: which column should grow as size
# grows, and which should stay roughly flat?
import time

<<<<<<< HEAD
# TODO: Put a Stopwatch on Both Searches at All Three Sizes and Record the Numbers

=======
# TODO: predict first: which time grows with size? Write it here:
# Prediction: Large would grow in size, medium would saty roughly flat
def time_i():
# TODO: make a list of (size, batch) pairs for your three batches
# TODO: loop over that list: for size, batch in pairs:
# TODO:   lookup = build_lookup(batch)
# TODO:   start = time.perf_counter()
# TODO:   run find_by_name_linear(batch, "NotThere")
# TODO:   linear_time = time.perf_counter() - start
# TODO:   time lookup.get("NotThere") the same way, as dict_time
# TODO:   print(size, linear_time, dict_time)
# TODO: search for "NotThere" on purpose: a missing name is the worst case
# TODO: 1.5e-06 in your output means 0.0000015 seconds
>>>>>>> 562e0a5 (adding changes)
# ===== Step 4: Answer Your Manager's Question in One Sentence, in Big-O Terms =====

# Your answer:
#
#

# ===== Step 5: Optional Stretch: Ask an AI How to Speed Up Your Linear Scan, Then Make It Prove It =====
# Stretch work only - beyond the core lab budget. Take it if you finish
# Steps 1-4 early. Same 'verify before trusting' habit from Module 0's
# AI-literacy lesson, now applied to a code-optimization claim instead of a
# chatbot fact claim.

# Your answer:
#
#

# ----- Share Out -----
# Last 15 minutes, back together as a class. Bring:
#
# Bring your numbers, not a summary of them. Specifically:
# - Your timings at each batch size, for both searches. Everyone tested a
#   different class on a different laptop, so the raw numbers won't match -
#   put yours up anyway.
# - Which column changed as the batch grew, and which one didn't. - The
#   batch size where the difference stopped being something you had to
#   squint at.
# - Whether anything surprised you. A linear scan that looked suspiciously
#   flat is worth raising - say what you found out was going on.
# - If you tried the AI stretch: what it claimed, and whether your own
#   timings actually backed it up. "It was wrong" is a good answer if you
#   can show the number that proves it.
#
# Be ready for "why does that happen?" - the timings are evidence, and the
# explanation is what's being assessed.
#
# Be ready to answer "why did you do it that way?"

# Your notes for the share out:
#
#
