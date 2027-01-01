import json
from datetime import datetime, timezone

DEVICE_ID = "8925"

eventos = [
    {"event_id": "E001", "device_id": DEVICE_ID, "temperatura": 25.5},
    {"event_id": "E001", "device_id": DEVICE_ID, "temperatura": 25.5},
    {"event_id": "E002", "device_id": DEVICE_ID, "temperatura": "invalida"},
    {"event_id": "E003", "device_id": DEVICE_ID, "temperatura": 27.0}
]

processados = []
dlq = []
eventos_recebidos = 0
duplicados = 0
ids_processados = set()

with open("logs-pipeline-8925.txt", "w", encoding="utf-8") as log:
    def registrar(mensagem):
        linha = f"{datetime.now(timezone.utc).isoformat()} | {mensagem}"
        print(linha)
        log.write(linha + "\n")

    registrar("INICIO DA INGESTAO - DEVICE_ID=8925")

    for evento in eventos:
        eventos_recebidos += 1
        registrar(f"RECEBIDO: {json.dumps(evento)}")

        event_id = evento.get("event_id")

        if event_id in ids_processados:
            duplicados += 1
            registrar(f"DUPLICADO DESCARTADO: {event_id}")
            continue

        if not isinstance(evento.get("temperatura"), (int, float)):
            dlq.append(evento)
            registrar(f"EVENTO INVALIDO ENVIADO PARA DLQ: {event_id}")
            continue

        ids_processados.add(event_id)
        processados.append(evento)
        registrar(f"EVENTO PROCESSADO: {event_id}")

    resumo = {
        "device_id": DEVICE_ID,
        "eventos_recebidos": eventos_recebidos,
        "eventos_processados": len(processados),
        "duplicados_descartados": duplicados,
        "eventos_na_dlq": len(dlq),
        "event_ids_processados": [e["event_id"] for e in processados],
        "status": "concluido",
        "data_processamento": datetime.now(timezone.utc).isoformat()
    }

    with open("resumo-pipeline-8925.json", "w", encoding="utf-8") as arquivo:
        json.dump(resumo, arquivo, indent=4, ensure_ascii=False)

    registrar(f"RESUMO FINAL: {json.dumps(resumo, ensure_ascii=False)}")
    registrar("FIM DO PROCESSAMENTO")
