import os
from flask import Flask, send_from_directory
from students import student_bp
from schema import init_db
from students.route import students_bp


