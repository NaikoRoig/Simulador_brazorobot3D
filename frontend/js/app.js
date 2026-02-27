// --- 3D SCENE SETUP ---
const container = document.getElementById('three-container');
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(75, container.clientWidth / container.clientHeight, 0.1, 1000);
const renderer = new THREE.WebGLRenderer({ antialias: true });

renderer.setSize(container.clientWidth, container.clientHeight);
container.appendChild(renderer.domElement);

// Lighting
const light = new THREE.AmbientLight(0x404040);
const pointLight = new THREE.PointLight(0x00f2ff, 1, 100);
pointLight.position.set(10, 10, 10);
scene.add(light, pointLight);

// Cobot Representation (Simplified 6-DOF mock)
const cobotGroup = new THREE.Group();
const baseGeom = new THREE.CylinderGeometry(1, 1, 0.5, 32);
const baseMat = new THREE.MeshPhongMaterial({ color: 0x222222 });
const base = new THREE.Mesh(baseGeom, baseMat);
cobotGroup.add(base);

// Arm Segments
const arm1Geom = new THREE.BoxGeometry(0.5, 2, 0.5);
const armMat = new THREE.MeshPhongMaterial({ color: 0x7000ff });
const arm1 = new THREE.Mesh(arm1Geom, armMat);
arm1.position.y = 1.2;
cobotGroup.add(arm1);

scene.add(cobotGroup);
camera.position.z = 8;
camera.position.y = 3;
camera.lookAt(0, 0, 0);

// Animation Loop
function animate() {
    requestAnimationFrame(animate);
    // Subtle breathing animation
    cobotGroup.rotation.y += 0.005;
    renderer.render(scene, camera);
}
animate();

// --- WEBSOCKET SYNC ---
const ws = new WebSocket(`ws://${window.location.host}/ws/digital-twin`);
const trafficLight = document.getElementById('traffic-light');
const healthLabel = document.getElementById('health-label');
const consoleLogs = document.getElementById('console-logs');

ws.onmessage = (event) => {
    const data = JSON.parse(event.data);

    // Update Sensors
    document.getElementById('vibration-val').innerText = data.sensors.vibration.toFixed(2);
    document.getElementById('temp-val').innerText = data.sensors.temperature.toFixed(1);
    document.getElementById('pressure-val').innerText = data.sensors.pressure.toFixed(2);

    // Update Health UI
    updateHealth(data.health);
};

function updateHealth(health) {
    trafficLight.className = 'traffic-light';
    if (health.status === 'CRITICAL') {
        trafficLight.classList.add('red');
        healthLabel.innerText = 'IMMINENT FAILURE DETECTED';
        health.alerts.forEach(alert => {
            logToConsole(`[CRITICAL]: ${alert.cause} en ${alert.piece}. Fallo en aprox. ${alert.ttf}`, 'critical');
        });
    } else if (health.status === 'WARNING') {
        trafficLight.classList.add('yellow');
        healthLabel.innerText = 'MAINTENANCE REQUIRED';
    } else {
        trafficLight.classList.add('green');
        healthLabel.innerText = 'SYSTEM HEALTHY';
    }
}

function logToConsole(msg, type) {
    const entry = document.createElement('div');
    entry.className = `log-entry ${type}`;
    entry.innerText = msg;
    consoleLogs.prepend(entry);

    // Limit log size
    if (consoleLogs.childElementCount > 10) {
        consoleLogs.lastElementChild.remove();
    }
}

// Window Resize
window.addEventListener('resize', () => {
    camera.aspect = container.clientWidth / container.clientHeight;
    camera.updateProjectionMatrix();
    renderer.setSize(container.clientWidth, container.clientHeight);
});
