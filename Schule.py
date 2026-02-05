import streamlit as st  

st.set_page_config(
    page_title="Schule & Leistung – Eine kritische Betrachtung",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Ist Schule ein verlässlicher Maßstab für Können?")
st.write(
    "Diese Anwendung stellt eine ruhige, differenzierte Argumentation dar, "
    "warum schulische Leistung nicht automatisch Intelligenz, Arbeitsmoral oder Potenzial widerspiegelt."
)

st.divider()

sections = {
    "Anpassung an ein System": """
Schulische Leistung misst vor allem, wie gut sich jemand an ein festes System anpasst.
Zeitpläne, Aufgabenformate und Erwartungshaltungen begünstigen bestimmte Lernstile,
während andere Formen von Intelligenz oder Kreativität kaum sichtbar werden.
""",

    "Noten vs. echtes Verständnis": """
Noten belohnen häufig Kurzzeit-Auswendiglernen, Prüfungsstrategien und Stressresistenz.
Tiefes Verständnis, Transferwissen und langfristige Kompetenz werden dagegen selten zuverlässig erfasst.
""",

    "Unbewertete Schlüsselkompetenzen": """
Fähigkeiten wie kritisches Denken, emotionale Intelligenz, soziale Kompetenz,
Problemlösungsfähigkeit oder Unternehmergeist spielen im Notensystem kaum eine Rolle –
obwohl sie im echten Leben zentral sind.
""",

    "Erfolg trotz schlechter Noten": """
Viele erfolgreiche Menschen waren schulisch durchschnittlich oder schlecht.
Ihre Lebensleistung zeigt, dass Zeugnisse kein verlässlicher Indikator
für Kreativität, Durchhaltevermögen oder Zukunftsfähigkeit sind.
""",

    "Äußere Faktoren": """
Soziales Umfeld, finanzielle Lage, mentale Gesundheit und Lehrqualität
beeinflussen schulische Ergebnisse massiv – unabhängig von Einsatz oder Fleiß.
""",

    "Lernen außerhalb der Schule": """
Außerschulisches Lernen ist oft freiwilliger, praxisnäher und nachhaltiger.
Motivation entsteht aus Interesse, nicht aus Notendruck.
""",

    "Schule als Werkzeug": """
Schule kann ein hilfreiches Werkzeug sein – aber kein Maßstab für menschlichen Wert,
Potenzial oder Intelligenz.
"""
}

for title, content in sections.items():
    with st.expander(title):
        st.write(content)

st.divider()

st.info(
    "💡 Ziel dieser Darstellung ist nicht, Schule abzuwerten, "
    "sondern ein differenzierteres Verständnis von Lernen und Leistung zu fördern."
)
