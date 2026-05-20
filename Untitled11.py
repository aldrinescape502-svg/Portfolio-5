#!/usr/bin/env python
# coding: utf-8

# ## PROGRAM TITLE: STUDENT STUDY NOTES AND ANALYZER

# In[1]:


# This program demonstrates the notes of students, I will use it for keeping track of my lessons.


# In[2]:


# It is also inspired by students who create study reminders, notes, and review messages.


# In[3]:


# SECTION 1: STUDENT INFORMATION INPUT


# In[6]:


# Ask the student to enter their name
student_name = input("Enter your name:")


# In[5]:


# Remove unnecessary spaces
clean_name = student_name.strip()


# In[7]:


# Ask the student to enter their favorite subject
favorite_subject = input("Enter your favorite subject:")


# In[8]:


# Ask the student to enter a study reminder or note
study_note = input("Enter your study reminder or note:")


# In[276]:


# SECTION 2: DISPLAY STUDENT PROFILE


# In[277]:


print("==============================")
print("        STUDENT PROFILE              ")
print("==============================")

# String concatenation combines multiple strings
welcome_message = "Hello, " + clean_name + "!"

print(welcome_message)
print("Favorite Subject:", favorite_subject)
print("Study Reminder:", study_note)


# In[278]:


# SECTION 3: STRING LENGTH
print("====================================")
print("        NOTE ANALYSIS")
print("====================================")

note_length = len(study_note)

print("Total characters in note:", note_length)


# In[279]:


# SECTION 4: STRING INDEXING

# Display first letter of the student's name
print("First letter of your name:", clean_name[0])

# Display last letter of the student's name
print("Last letter of your name:", clean_name[-1])


# In[280]:


# SECTION 5: STRING SLICING

# Display first 3 letters
print("First 3 letters of your name:", clean_name[:3])

# Display last 3 letters
print("Last 3 letters of your name:", clean_name[-3:])


# In[281]:


# SECTION 6: CASE CONVERSION

print("\n====================================")
print("        CASE CONVERSION")
print("====================================")

# Convert name to uppercase
print("Uppercase Name:", clean_name.upper())

# Convert subject to lowercase
print("Lowercase Subject:", favorite_subject.lower())


# In[282]:


# SECTION 7: LOOPING THROUGH STRINGS

vowel_count = 0

# Loop through each character
for letter in study_note.lower():

    # Check if character is a vowel
    if letter in "aeiou":
        vowel_count = vowel_count + 1

print("Number of vowels in note:", vowel_count)


# In[283]:


# SECTION 8: SEARCHING USING find()

print("====================================")
print("         WORD SEARCH")
print("====================================")

# Search for the word "exam"
position = study_note.lower().find("exam")

# If found, find() returns its position
if position != -1:
    print("The word 'exam' was found at index:", position)

# If not found, find() returns -1
else:
    print("The word 'exam' was not found.")


# In[284]:


# SECTION 9: SEARCH AND REPLACE

print("\n====================================")
print("       REMINDER EDITOR")
print("====================================")

# Replace words inside the note
updated_note = study_note.replace("late", "early")

print("Updated Reminder:")
print(updated_note)


# In[285]:


# SECTION 10: PREFIX CHECK

print("\n====================================")
print("        PREFIX CHECK")
print("====================================")

# Check if the note starts with "Study"
if study_note.startswith("Study"):
    print("Your reminder starts with 'Study'")

else:
    print("Your reminder does not start with 'Study'")


# In[286]:


# SECTION 11: STUDENT TAG GENERATOR

print("\n====================================")
print("      STUDENT TAG GENERATOR")
print("====================================")

# Convert name to lowercase
student_tag = clean_name.lower()

# Replace spaces with underscores
student_tag = student_tag.replace(" ", "_")

# Add a study tag
student_tag = student_tag + "_study"

print("Generated Student Tag:", student_tag)


# In[287]:


# SECTION 12: FINAL MESSAGE

print("\n====================================")
print("         PROGRAM FINISHED")
print("====================================")

print("Thank you for using the")
print("Student Study Notes and")
print("Reminder Analyzer!")
print("Good luck with your studies!")

