import json
import os
os.chdir(os.path.dirname(__file__))

# Apertura di tutti i file dei dati annuali
anni = {}
for anno in range(2016, 2026):
    nome_file = (f"{anno}.json")
    with open(nome_file, "r", encoding="utf-8") as f:   # with serve per chiudere il file in modo automatico
        anni[str(anno)] = json.load(f)  # Salva il contenuto del file json all'interno del dizionario anni

# Apertura file stazioni
with open("Stazioni.json", "r", encoding="utf-8") as f:
    stazioni = json.load(f)     # Stazioni in questo modo diventa un dizionario python

# Lista che conterrà tutte le stazioni
file_finale = []

# Iterazione del file e scrittura
for stazione in stazioni["features"]:
    props = stazione["properties"]
    id_stazione = props["id_amat"]
    nome_stazione = props.get("nome", "")   # Se nome non esiste mette una stringa vuota
    stazione_finale = {
        "id_stazione": id_stazione,
        "nome": nome_stazione,
        "dati": {}
    }

    # Suddivisione dati per anno + controllo valore diverso da null
    # dati_annuali è una lista di record
    for anno, dati_annuali in anni.items():
        dati_filtrati = [
            {
                **record,   # Copia tutte le coppie chiave valore di questo dizionario nel file
                "stazione_id": int(record["stazione_id"]),
                "valore": float(record["valore"])
            }
            for record in dati_annuali
            if record.get("valore") is not None     # Scarta i valori null
            and str(record.get("stazione_id")) == str(id_stazione)      # Tiene solo i record della stazione corrente
        ]

        stazione_finale["dati"][anno] = dati_filtrati   # Salva i file filtrati nell'anno giusto

    file_finale.append(stazione_finale)

# Scrittura file finale
with open("fileFinito.json", "w", encoding="utf-8") as f:
    json.dump(file_finale, f, ensure_ascii=False, indent=4)     # Crea un file json finale