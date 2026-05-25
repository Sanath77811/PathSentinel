from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="PathSentinel"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "message": "PathSentinel Backend Connected Successfully"
    }
from backend.scanner import run_scan
@app.get("/scan/{target}")
def scan_target(target: str):
    return run_scan(target)
from backend.graph_engine import build_graph
import networkx as nx
@app.get("/graph/{target}")
def generate_graph(target: str):
    scan_data = run_scan(target)

    graph = build_graph(scan_data)

    return {
        "nodes": list(graph.nodes()),
        "edges": list(graph.edges())
    }
from backend.exposure_engine import calculate_exposure
@app.get("/exposure/{target}")
def get_exposure(target: str):

    scan_data = run_scan(target)

    exposure = calculate_exposure(scan_data)

    return exposure
from backend.prioritizer import prioritize_threats
@app.get("/priorities/{target}")
def get_priorities(target: str):

    scan_data = run_scan(target)

    priorities = prioritize_threats(scan_data)

    return priorities
from backend.chokepoint_engine import detect_choke_points
@app.get("/chokepoints/{target}")
def get_choke_points(target: str):

    scan_data = run_scan(target)

    graph = build_graph(scan_data)

    choke_points = detect_choke_points(graph)

    return choke_points
from backend.lateral_movement import analyze_lateral_movement
@app.get("/lateral/{target}")
def get_lateral_movement(target: str):

    scan_data = run_scan(target)

    graph = build_graph(scan_data)

    movement = analyze_lateral_movement(graph)

    return movement
from backend.impact_analysis import analyze_attack_impact
@app.get("/impact/{target}")
def get_attack_impact(target: str):

    scan_data = run_scan(target)

    graph = build_graph(scan_data)

    impact = analyze_attack_impact(graph)

    return impact