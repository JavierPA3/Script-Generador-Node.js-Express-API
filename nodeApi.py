import os
import json
import subprocess
import sys
PROYECTO = input("Introduce el nombre de la API: ").strip()

if not PROYECTO:
    print("Debes indicar un nombre válido para la API.")
    sys.exit(1)
os.makedirs(PROYECTO, exist_ok=True)
os.chdir(PROYECTO)

subprocess.run(["npm.cmd", "init", "-y"], check=True)

subprocess.run(["npm.cmd", "install", "express"], check=True)
subprocess.run(["npm.cmd", "install", "--save-dev", "nodemon"], check=True)

package = {
    "name": PROYECTO,
    "version": "1.0.0",
    "type": "module",
    "main": "index.js",
    "scripts": {
        "start": "node index.js",
        "dev": "nodemon index.js"
    },
    "dependencies": {
        "express": "^4.19.2"
    },
    "devDependencies": {
        "nodemon": "^3.1.0"
    }
}
with open("package.json", "w", encoding="utf-8") as f:
    json.dump(package, f, indent=2)

for folder in ["db", "models", "controllers", "routes", "middleware"]:
    os.makedirs(folder, exist_ok=True)

index_js = f"""import express from "express";
import rutas from "./routes/routes.js";

const app = express();
app.use(express.json());

app.use("/", rutas);

// Ruta de prueba
app.get("/", (req, res) => {{ res.json({{ mensaje: "API funcionando correctamente!" }}); }});

const PORT = 3000;
app.listen(PORT, () => {{ console.log(`Servidor corriendo en http://localhost:${{PORT}}`); }});
"""

with open("index.js", "w", encoding="utf-8") as f:
    f.write(index_js)

routes_js = """import { Router } from "express";

const router = Router();

router.get("/prueba", (req, res) => { res.json({ mensaje: "Hola mundo" }); });

export default router;
"""

with open("routes/routes.js", "w", encoding="utf-8") as f:
    f.write(routes_js)

print(f"\nProyecto '{PROYECTO}' creado correctamente!")
print("Para iniciarlo ejecuta:")
print(f"  cd {PROYECTO}")
print("  npm run dev")
