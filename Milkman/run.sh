#!/bin/bash
# Quick Setup Guide for MilkMan Platform

echo "========================================="
echo "  MilkMan - Dairy Delivery Platform"
echo "  Setup & Run Guide"
echo "========================================="
echo ""

# Navigate to project
cd "r:\Intern Biz\DJango_Milkman\Milkman"

# Activate virtual environment
echo "[1/4] Activating virtual environment..."
env\Scripts\activate

echo "[2/4] Running migrations..."
python manage.py migrate

echo "[3/4] Creating admin user..."
echo "Please enter admin credentials:"
python manage.py createsuperuser

echo "[4/4] Starting development server..."
echo ""
echo "========================================="
echo "  Server is starting..."
echo ""
echo "  Front-end: http://localhost:8000/"
echo "  Admin:     http://localhost:8000/admin/"
echo ""
echo "========================================="
echo ""

python manage.py runserver

echo ""
echo "========================================="
echo "  Server stopped"
echo "========================================="
