#!/bin/bash
# Author: Kashif Khan (Roll No: 2601010298)
# Description: Prints a formatted system information report

echo "=========================================="
echo "        SYSTEM INFORMATION REPORT         "
echo "=========================================="
echo "Name        : Kashif Khan"
echo "Roll Number : 2601010298"
echo "Date        : $(date)"
echo "------------------------------------------"

CPU_MODEL=$(lscpu | grep "Model name:" | sed 's/Model name:[[:space:]]*//')
CPU_CORES=$(lscpu | grep "^CPU(s):" | awk '{print $2}')
echo "CPU Model   : $CPU_MODEL"
echo "CPU Cores   : $CPU_CORES"

TOTAL_MEM=$(free -h | awk '/^Mem:/ {print $2}')
USED_MEM=$(free -h | awk '/^Mem:/ {print $3}')
echo "Memory      : Total = $TOTAL_MEM | Used = $USED_MEM"

echo "------------------------------------------"
echo "Top 3 Processes by CPU Usage:"
ps aux --sort=-%cpu | head -n 4
echo "------------------------------------------"
echo "Report generated successfully."
echo "=========================================="
