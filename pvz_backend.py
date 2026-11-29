import threading
import time
import pvz_core

from flask import Flask, jsonify, request
from flask_cors import CORS
app = Flask(__name__)
CORS(app)

@app.route('/add_zombie', methods=['POST'])
def add_zombie():
    zombie = pvz_core.Zombie()
    pvz_core.zombies.append(zombie)
    threading.Thread(target=zombie.run, name=f"Zombie-{len(pvz_core.zombies)}", daemon=True).start()
    return jsonify({"message": "Zombie added!"}), 200


@app.route('/add_peashooter', methods=['POST'])
def add_peashooter():
    peashooter_pos = request.json.get('position', 100)
    peashooter = pvz_core.Peashooter()
    peashooter.position = peashooter_pos
    pvz_core.peashooters.append(peashooter)
    threading.Thread(target=peashooter.run, name=f"Peashooter-{len(pvz_core.peashooters)}", daemon=True).start()
    return jsonify({"message": "Peashooter added!"}), 200

@app.route('/status', methods=['GET'])
def status():
    zombies_status = [{"position": z.position, "hp": z.hp, "status": z.status} for z in pvz_core.zombies]
    peashooters_status = [{"position": p.position, "hp": p.hp, "status": p.status} for p in pvz_core.peashooters]
    peas_status = [{"position": pea.position, "pea_id": pea.pea_id} for pea in pvz_core.peas]
    
    return jsonify({
        "zombies": zombies_status,
        "peashooters": peashooters_status,
        "peas": peas_status
    }), 200

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8080)