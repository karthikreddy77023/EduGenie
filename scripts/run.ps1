<#!
.SYNOPSIS
Runs EduGenie locally using the active Python environment.
#>
python -m uvicorn app.main:app --reload
