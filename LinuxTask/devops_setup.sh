#!/bin/bash

mkdir -p MIDTERM/PythonScripts
mkdir -p MIDTERM/PostmanCollection
mkdir -p MIDTERM/Documentation
mkdir -p MIDTERM/Screenshots
mkdir -p MIDTERM/Recordings
mkdir -p MIDTERM/Backup

touch MIDTERM/Documentation/student_info.txt
touch MIDTERM/Documentation/log.txt

echo "Complete Name: Mohamed Ali Mohamed Ali Thabet" > MIDTERM/Documentation/student_info.txt
echo "Course and Section: BSCS" >> MIDTERM/Documentation/student_info.txt
echo "Date Executed: $(date)" >> MIDTERM/Documentation/student_info.txt

echo "Current Date and Time:"
date

echo "Current User:"
whoami

echo "Current Working Directory:"
pwd

echo "IP Address:"
hostname -I

cp MIDTERM/Documentation/* MIDTERM/Backup/

tar -czvf backup.tar.gz MIDTERM/Backup

ls -R MIDTERM
