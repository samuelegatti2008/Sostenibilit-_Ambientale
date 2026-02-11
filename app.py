import streamlit as st
import json
import pandas as pd
import matplotlib.pyplot as plt

# Configurazione della pagina principlae, layout largo
st.set_page_config(layout="wide", initial_sidebar_state="expanded")

# Aumenta margini laterali e mantiene padding superiore
# st.markdown scrive testo html, con css personalizzato
st.markdown("""
<style>
.block-container {
    padding-top: 1rem;
    padding-left: 10rem;
    padding-right: 10rem;
}
</style>
""", unsafe_allow_html=True)    # Permette html e css

# Titolo principale abbassato leggermente
st.markdown(
    "<h1 style='text-align: center; color: green; margin-top:20px'>Sostenibilità Ambientale</h1>",
    unsafe_allow_html=True
)

# Descrizione del progetto
st.markdown(
    "<h3 style='margin-top:0'>Il seguente progetto realizzato ha come obbiettivo di mostrare l'andamento annuale degli inquinanti, raccolti nelle stazioni di Milano, e inseriti nei data set. Una volta analizzato i file contenenti tutti i dati, li abbiamo analizzati, realizzando grafici e tabelle.</h3>",
    unsafe_allow_html=True
)

# Sottotitolo
st.markdown("<h4 style='margin-top:0'>Descrizione di qualche inquinante:</h4>", unsafe_allow_html=True)

# Descrizione inquinanti
st.markdown("""
    <h6 style='margin-top:0'>C6H6: L’inquinante C₆H6, o benzene è un idrocarburo aromatico costituito da sei atomi di carbonio e sei di idrogeno disposti in una struttura ad anello. A temperatura ambiente è un liquido incolore, molto volatile e con un odore dolciastro caratteristico. Si trova nel petrolio e nei suoi derivati, nelle emissioni dei veicoli, nei fumi di combustione e nell'industri chimica come solvente. Il benzene è molto pericoloso perché è cancerogeno, danneggia il midollo osseo, provoca mal di testa e vertigini e contribuisce all'inquinamento atmosferico.</h6>
    <h6 style='margin-top:0'>SO2: L’SO2, o anidride solforosa, è un gas incolore dall’odore pungente e irritante, prodotto principalmente dalla combustione di combustibili fossili contenenti zolfo come carbone e petrolio. Viene emesso soprattutto da centrali termoelettriche, impianti industriali, raffinerie e, in misura minore, dai motori diesel e dalle eruzioni vulcaniche. In atmosfera può reagire con l’ossigeno e il vapore acqueo formando acido solforico, contribuendo alla formazione di aerosol e piogge acide. L’anidride solforosa è pericolosa perché è fortemente irritante per le vie respiratorie. L’esposizione prolungata a concentrazioni elevate può ridurre la funzionalità polmonare. Dal punto di vista ambientale, l’SO₂ danneggia la vegetazione ed è considerati uno degli inquinanti atmosferici più rilevanti da controllare.</h6>
    <h6 style='margin-top:0'>NO2: L’NO₂, o biossido di azoto, è un gas di colore bruno-rossastro dall’odore acre e irritante. Si forma principalmente durante i processi di combustione ad alte temperature, in particolare nei motori dei veicoli, nelle centrali termoelettriche e negli impianti di riscaldamento. In atmosfera fa parte degli ossidi di azoto ed è un importante inquinante tipico delle aree urbane con traffico intenso. Il biossido di azoto è pericoloso perché agisce come irritante per l’apparato respiratorio e può penetrare in profondità nei polmoni. A lungo termine contribuisce allo sviluppo di malattie respiratorie croniche. Inoltre l’NO₂ partecipa a reazioni chimiche che portano alla formazione di ozono troposferico e di particolato secondario, aumentando ulteriormente l’impatto negativo sulla salute umana e sull’ambiente.</h6>
""", unsafe_allow_html=True)

# Titolo della sezione analisi inquinanti
st.markdown(
    "<h1 style='text-align: center; color: green; margin-top:20px'>Analisi Inquinanti</h1>",
    unsafe_allow_html=True
)

# Caricamento file finale
with open("fileFinito.json", "r", encoding="utf-8") as f:
    dati_stazioni = json.load(f)

# Prepara la lista completa di tutti gli inquinanti disponibili
inquinanti_set = set()      # Prende tutti gli inquinanti senza duplicarli
for stazione in dati_stazioni:
    for anno, records in stazione["dati"].items():  # Ciclo su ogni anno della stazione
        for record in records:      # Ciclo per inserire tutti gli inquinanti
            inquinanti_set.add(record["inquinante"])

# Converte il tutto in una lista ordinata
inquinanti_lista = sorted(list(inquinanti_set))

# Selezione inquinante da parte dell'utente, con menu a tendina
inquinante_scelto = st.selectbox("Seleziona un inquinante", inquinanti_lista)

# Calcolo media annuale
medie_annuali = {}
for anno in range(2016, 2026):
    valori = []
    for stazione in dati_stazioni:
        records = stazione["dati"].get(str(anno), [])   # Preleva i dati anno per anno, controllando che esista
        for record in records:
            if record["inquinante"] == inquinante_scelto and record["valore"] is not None:      # Prende solo l'inquinante scelto
                valori.append(record["valore"])
    if valori:
        medie_annuali[anno] = sum(valori) / len(valori)     # Fa la media matematica
    else:
        medie_annuali[anno] = None  # nessun dato per quell'anno

# Creazione dataframe per il grafico ( Pandas )
df = pd.DataFrame({
    "Anno": list(medie_annuali.keys()),     # Aggiunge l'anno e la media all'interno della tabella
    "Media": list(medie_annuali.values())
})

# Visualizzazione tabella centrata
st.markdown(f"<h3 style='text-align:center'>Media annuale di {inquinante_scelto}</h3>", unsafe_allow_html=True)
st.dataframe(
    df.style.set_properties(**{'text-align': 'center'})
       .set_table_styles([{'selector': 'th', 'props': [('text-align', 'center')]}])
)

# Grafico matplotlib più compatto
fig, ax = plt.subplots(figsize=(7,4))
ax.plot(df["Anno"], df["Media"], marker='o', linestyle='-', color='green')      # Creazione del grafico a linee
ax.set_xlabel("Anno")
ax.set_ylabel(f"Media {inquinante_scelto}")
ax.set_title(f"Media annuale di {inquinante_scelto} negli ultimi 10 anni")
ax.grid(True)
st.pyplot(fig)      # Mostra il grafico nella pagina web

# Osservazione degli inquindanti
st.markdown("""
    <h6 style='margin-top:0'>C6H6: L'andamento di questo inquinante è molto variabile negli anni, presenta dei picchi alti nel 2017 e nel 2024.</h6>
    <h6 style='margin-top:0'>CO_8h: Il grafico di questo inquinante tende a scendere negli anni fino al 2023 per poi salire nel 2024 con un picco molto alto.</h6>
    <h6 style='margin-top:0'>NO2: L'andamento del biossido di ozoto è calante negli anni fino a raggiungere il valore minimo nel 2023.</h6>
    <h6 style='margin-top:0'>O3: L'inquinante ha un calo nel 2024 per poi risalire leggermente nel 2025.</h6>
    <h6 style='margin-top:0'>PM10: L'andamento è molto variabile di anno in anno, salendo e scendendo costantemente.</h6>
    <h6 style='margin-top:0'>PM25: L'andamento è molto variabile di anno in anno, salendo e scendendo costantemente.</h6>
    <h6 style='margin-top:0'>SO2: L'andamento è variabile nel tempo ma raggiunge picchi nel 2016 e nel 2020.</h6>
""", unsafe_allow_html=True)

#4

st.markdown(
    "<h1 style='text-align: center; color: green; margin-top:40px'>Analisi per Stazione (Media 10 anni)</h1>",
    unsafe_allow_html=True
)

st.markdown(
    f"<h3 style='text-align:center'>Inquinante selezionato: {inquinante_scelto}</h3>",
    unsafe_allow_html=True
)

medie_stazioni = []

# Ciclo per tutte le stazioni, e calcolo della media per ogni stazione dato l'inquinante
for stazione in dati_stazioni:
    nome_stazione = stazione["nome"]
    valori = []
    for anno in range(2016, 2026):
        records = stazione["dati"].get(str(anno), [])       # Prende tutti i valori
        for record in records:
            if record["inquinante"] == inquinante_scelto and record["valore"] is not None:
                valori.append(record["valore"])
    if valori:
        media_10_anni = sum(valori) / len(valori)       # Calcolo della media
        medie_stazioni.append({
            "Stazione": nome_stazione,
            "Media 10 anni": media_10_anni
        })

# Creazione del dataframe contenente le medie delle stazioni calcolate precedentemente
df_stazioni = pd.DataFrame(medie_stazioni)

# Ordina dalla più critica alla meno critica
df_stazioni = df_stazioni.sort_values(
    by="Media 10 anni",
    ascending=False     # Ordine decrescente
).reset_index(drop=True)    # Reset dell'indice

# Indice da 1
df_stazioni.index = df_stazioni.index + 1
# Titolo della tabella
st.markdown(
    "<h3 style='text-align:center'>Media su 10 anni per tutte le stazioni</h3>",
    unsafe_allow_html=True
)
# Visualizzazione della tabella
st.dataframe(
    df_stazioni
    .style.format({"Media 10 anni": "{:.2f}"})      # Serve per far visualizzare solo 2 decimali all'interno della tabella
    .set_properties(**{'text-align': 'center'})
    .set_table_styles([{'selector': 'th', 'props': [('text-align', 'center')]}])
)

# Prime stazioni più critiche
top5_stazioni = df_stazioni.head(5)
# Stabilisce le dimensioni del grafico
fig, ax = plt.subplots(figsize=(8, 4))
# Creazione del grafico a barre, ogni barra rappresenta una stazione
ax.bar(
    top5_stazioni["Stazione"],
    top5_stazioni["Media 10 anni"],
    color="green"
)
# Dati contnuti dal grafico, compreso scritte sul contenuto degli assi
ax.set_xlabel("Stazione")
ax.set_ylabel(f"Media 10 anni {inquinante_scelto}")
ax.set_title(f"Top 5 stazioni più critiche – {inquinante_scelto}")
ax.tick_params(axis='x', rotation=30)
ax.grid(axis="y")
st.pyplot(fig)

#5
st.markdown(
    "<h1 style='text-align: center; color: green; margin-top:40px'>Andamento Ultimo Anno Disponibile</h1>",
    unsafe_allow_html=True
)

# Selezione stazione
stazione_scelta = st.selectbox("Seleziona una stazione",[s["nome"] for s in dati_stazioni])

# Selezione inquinante
inquinante_scelto_ultimo = st.selectbox("Seleziona un inquinante",inquinanti_lista,key="ultimo_anno")

# Trova i dati della stazione selezionata
dati_stazione = next(s for s in dati_stazioni if s["nome"] == stazione_scelta)

# Trova l'ultimo anno disponibile
ultimi_anni = list(dati_stazione["dati"].keys())
ultimo_anno = max(ultimi_anni)
st.markdown(f"<h3 style='text-align:center'>Anno selezionato: {ultimo_anno}</h3>", unsafe_allow_html=True)

# Filtra dati per l'inquinante selezionato nell'ultimo anno
records_anno = [
    r for r in dati_stazione["dati"][ultimo_anno]
    if r["inquinante"] == inquinante_scelto_ultimo and r["valore"] is not None
]
# Gestione del caso senza dati
if not records_anno:
    st.warning("Nessun dato disponibile per questa combinazione stazione/inquinante nell'ultimo anno.")
else:
# Creazione DataFrame giornaliero
    df_anno = pd.DataFrame(records_anno)

# Converte correttamente i tipi
    df_anno["data"] = pd.to_datetime(df_anno["data"], errors="coerce")
    df_anno["valore"] = pd.to_numeric(df_anno["valore"], errors="coerce")

# Rimuove eventuali valori nulli
    df_anno = df_anno.dropna(subset=["data", "valore"])

# Ordina cronologicamente
    df_anno = df_anno.sort_values("data").reset_index(drop=True)

# Calcolo soglia picco
    media_valore = df_anno["valore"].mean()
    std_valore = df_anno["valore"].std()

    if pd.isna(std_valore):
        std_valore = 0

    soglia_picco = media_valore + std_valore

# Crea colonna picco
    df_anno["picco"] = df_anno["valore"] > soglia_picco

    st.write("Numero picchi trovati:", int(df_anno["picco"].sum()))

# Grafico andamento giornaliero
    fig, ax = plt.subplots(figsize=(10, 4))

    ax.plot(
        df_anno["data"],
        df_anno["valore"],
        linestyle='-',
        color='green',
        label='Valore'
    )

    ax.scatter(
        df_anno["data"],
        df_anno["valore"],
        color='green',
        s=20
    )

    ax.scatter(
        df_anno.loc[df_anno["picco"], "data"],
        df_anno.loc[df_anno["picco"], "valore"],
        color='blue',
        s=120,
        edgecolors='black',
        linewidth=1,
        zorder=5,
        label='Picco'
    )

    ax.set_xlabel("Data")
    ax.set_ylabel(f"Valore {inquinante_scelto_ultimo}")
    ax.set_title(f"Andamento giornaliero di {inquinante_scelto_ultimo} - {stazione_scelta} ({ultimo_anno})")
    ax.legend()
    ax.grid(True)

    st.pyplot(fig)