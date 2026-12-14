from flask import Flask, jsonify, request
from src.main.routes.calculators import calc_route_bp

app = Flask(__name__)
app.register_blueprint(calc_route_bp)
