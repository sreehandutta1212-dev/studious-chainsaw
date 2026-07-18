import os
from flask import Flask, send_from_directory
from schema import init_db
from routes.students import students_bp

if __name__ == "__main__":
    init_db()
    
