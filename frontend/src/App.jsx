import { useEffect, useState } from "react";

import {
  ReactFlow
} from "@xyflow/react";

import "@xyflow/react/dist/style.css";

import "./App.css";

function App() {

  const [elements, setElements] = useState([]);
  const [exposure, setExposure] = useState(null);
  const [priorities, setPriorities] = useState([]);
  const [chokePoints, setChokePoints] = useState([]);
  const [lateralMovement, setLateralMovement] = useState([]);
  const [impactAnalysis, setImpactAnalysis] = useState([]);
  const [target, setTarget] = useState("scanme.nmap.org");

  const runScan = () => {
    fetch(`http://127.0.0.1:8000/impact/${target}`)
  .then((res) => res.json())
  .then((data) => {
    setImpactAnalysis(data);
  });
    fetch(`http://127.0.0.1:8000/lateral/${target}`)
  .then((res) => res.json())
  .then((data) => {
    setLateralMovement(data);
  });
    

    // Fetch Priorities
    fetch(`http://127.0.0.1:8000/priorities/${target}`)
      .then((res) => res.json())
      .then((data) => {
        setPriorities(data);
      });

    // Fetch Exposure
    fetch(`http://127.0.0.1:8000/exposure/${target}`)
      .then((res) => res.json())
      .then((data) => {
        setExposure(data);
      });

    // Fetch Choke Points
    fetch(`http://127.0.0.1:8000/chokepoints/${target}`)
      .then((res) => res.json())
      .then((data) => {
        setChokePoints(data);
      });

    // Fetch Graph
    fetch(`http://127.0.0.1:8000/graph/${target}`)
      .then((res) => res.json())
      .then((data) => {

        const nodes = data.nodes.map((node, index) => ({
          id: node,
          data: { label: node },
          position: {
            x: 250 * index,
            y: 100
          }
        }));

        const edges = data.edges.map((edge, index) => ({
          id: `e${index}`,
          source: edge[0],
          target: edge[1]
        }));

        setElements([...nodes, ...edges]);

      });

  };

  useEffect(() => {

    runScan();

  }, []);

  return (

    <div className="app-container">

      {/* Sidebar */}
      <div className="sidebar">

        <h1>PathSentinel</h1>

        <ul>
          <li>Dashboard</li>
          <li>Attack Graphs</li>
          <li>Exposure</li>
          <li>Scans</li>
          <li>Logs</li>
        </ul>

      </div>

      {/* Main Content */}
      <div className="main-content">

        <h1>Attack Path Dashboard</h1>

        {/* Scan Controls */}
        <div className="scan-controls">

          <input
            type="text"
            value={target}
            onChange={(e) => setTarget(e.target.value)}
            placeholder="Enter target"
            className="target-input"
          />

          <button onClick={runScan} className="scan-button">
            Run Scan
          </button>

        </div>

        {/* Exposure Panel */}
        {exposure && (
          <div className="exposure-panel">

            <h2>
              Exposure Score: {exposure.exposure_score}/100
            </h2>

            <h3>Findings</h3>

            <ul>
              {exposure.findings.map((finding, index) => (
                <li key={index}>
                  {finding.service.toUpperCase()} Port {finding.port} - {finding.risk} Risk
                </li>
              ))}
            </ul>

          </div>
        )}

        {/* Priority Panel */}
        <div className="priority-panel">

          <h2>Threat Priorities</h2>

          <ul>
            {priorities.map((item, index) => (
              <li key={index}>

                <strong>{item.priority}</strong> - {item.service.toUpperCase()} Port {item.port}

                <br />

                {item.reason}

              </li>
            ))}
          </ul>

        </div>

        {/* Choke Point Panel */}
        <div className="chokepoint-panel">

          <h2>Critical Choke Points</h2>

          <ul>
            {chokePoints.map((point, index) => (
              <li key={index}>

                <strong>{point.node}</strong>

                <br />

                Connections: {point.connections}

                <br />

                {point.risk}

              </li>
            ))}
          </ul>

        </div>
        <div className="lateral-panel">

  <h2>Lateral Movement Analysis</h2>

  <ul>
    {lateralMovement.map((move, index) => (
      <li key={index}>

        <strong>{move.source}</strong>

        <br />

        Reachable:
        {move.reachable.join(", ")}

        <br />

        {move.risk}

      </li>
    ))}
  </ul>

</div>
<div className="impact-panel">

  <h2>Attack Impact Analysis</h2>

  <ul>
    {impactAnalysis.map((impact, index) => (
      <li key={index}>

        <strong>{impact.target}</strong>

        <br />

        Affected Systems:
        {impact.affected_systems.join(", ")}

        <br />

        Impact Level: {impact.impact_level}

      </li>
    ))}
  </ul>

</div>

        {/* Graph Visualization */}
        <div style={{ width: "100%", height: "500px" }}>

          <ReactFlow
            nodes={elements.filter((el) => !el.source)}
            edges={elements.filter((el) => el.source)}
          />

        </div>

      </div>

    </div>

  );
}

export default App;