# THE FIRST FLIGHT - Wright Brother 1903
### A Cinematic OpenGL Experience

This project is a 3D cinematic simulation of the Wright brother's historic first flight on December 17, 1903. Built using **Python**, **Pygame**, and **PyOpenGL**, it features a sequence of events, dynamic lighting, particle systems (smoke, wind, and sand), and a narrated subtitle system.

---

## Setup and Installation

Follow these steps to set up your environment and run the simulation.

### 1. Create and Activate a Virtual Environment
It is highly recommended to use a virtual environment to manage dependencies and avoid conflicts with your system Python.

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```


### 2. Install Dependencies
Once the virtual environment is activated, install the required packages using the provided requirements.txt:
```bash
pip install -r requirements.txt
```

- `Note`: This project requires `numpy`, `PyOpenGL`, `PyOpenGL_accelerate`, and `pygame`.

### 3. Running the Simulation
Ensure your virtual environment is still active, then execute the main script:
```
python test.py
```

### 4. Controls
- `SPACE`: Skip to the next cinematic beat.

- `R`: Restart the simulation from the beginning.

- `F`: Toggle Fullscreen mode.

- `ESC`: Quit the application.


### 5. Cinematic Sequence
The simulation follows a scripted timeline of the historic event:

- `Dawn Reveal`: A visual reveal of the Kitty Hawk landscape.

- `Preflight & Dialogue`: Wilbur and Orville discuss technical conditions like wind speed and engine oil.

- `Engine Start`: The custom-built engine sputters to life.

- `Liftoff`: The 12-second flight that changed history, featuring a real-time flight clock.

- `Epilogue & Monologue`: A reflection on the significance of the achievement.

### 6. Technical Details
- `Graphics`: Utilizes the OpenGL fixed-function pipeline for 3D rendering.

- `Simulation`: Includes custom classes for Wind, Smoke, and Burst (sand) particle effects.

- `Terrain`: Procedurally generated dunes created via sine and cosine wave displacement.

- `Environment`: Optimized for Ubuntu 24.04 on an HP Laptop 15s.

### 7. Project Structure
- `test.py`: The core source code containing the OpenGL rendering logic, cinematic state machine, and simulation loop.

- `requirements.txt`: The list of necessary Python libraries for the environment.