import json

# Abrir archivos
with open("following.json", "r", encoding="utf-8") as f:
    following_data = json.load(f)

with open("followers_1.json", "r", encoding="utf-8") as f:
    followers_data = json.load(f)

siguiendo = set()
seguidores = set()

# Usuarios que sigues
for persona in following_data["relationships_following"]:
    usuario = persona["title"].strip().lower()
    siguiendo.add(usuario)

# Usuarios que te siguen
for persona in followers_data:
    usuario = persona["string_list_data"][0]["value"].strip().lower()
    seguidores.add(usuario)

# Diferencia
no_me_siguen = siguiendo - seguidores

print("\nUsuarios que no te siguen de vuelta:\n")

for usuario in sorted(no_me_siguen):
    print(usuario)

print(f"\nTotal: {len(no_me_siguen)}")

# Guardar en archivo
with open("no_me_siguen.txt", "w", encoding="utf-8") as f:
    for usuario in sorted(no_me_siguen):
        f.write(usuario + "\n")

print("\nArchivo generado: no_me_siguen.txt")
